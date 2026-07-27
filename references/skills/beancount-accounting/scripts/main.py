import re
import csv
import sys
import os
import xml.etree.ElementTree as ET
from xml.dom import minidom
from datetime import datetime
from collections import defaultdict

# --- UTILS ---

def prettify(elem):
    rough_string = ET.tostring(elem, 'utf-8')
    reparsed = minidom.parseString(rough_string)
    return reparsed.toprettyxml(indent="  ")

def get_tally_group(account):
    if account.startswith('Assets:IN:Bank'): return 'Bank Accounts'
    if account.startswith('Assets:IN:FixedAssets'): return 'Fixed Assets'
    if account.startswith('Assets:IN:TDS'): return 'Duties & Taxes'
    if account.startswith('Liabilities'): return 'Current Liabilities'
    if account.startswith('Income'): return 'Sales Accounts'
    if account.startswith('Expenses'): return 'Indirect Expenses'
    if account.startswith('Equity'): return 'Capital Account'
    return 'Primary'

# --- PARSER ---

def parse_beancount(files):
    transactions = []
    accounts_seen = set()
    
    for file_path in files:
        if not os.path.exists(file_path):
            continue
        with open(file_path, 'r') as f:
            current_tx = None
            for line in f:
                line = line.strip()
                if not line or line.startswith(';'):
                    continue
                
                # Match transaction header
                header_match = re.match(r'^(\d{4}-\d{2}-\d{2})\s+\*\s+"([^"]+)"(?:\s+"([^"]+)")?', line)
                if header_match:
                    if current_tx: transactions.append(current_tx)
                    current_tx = {
                        'date': header_match.group(1),
                        'payee': header_match.group(2),
                        'narration': header_match.group(3) if header_match.group(3) else "",
                        'entries': []
                    }
                    continue
                
                # Match postings
                posting_match = re.search(r'^([\w:]+)\s+(-?[\d,.]+)\s+INR', line)
                if posting_match and current_tx:
                    acc = posting_match.group(1)
                    amt = float(posting_match.group(2).replace(',', ''))
                    accounts_seen.add(acc)
                    current_tx['entries'].append({'account': acc, 'amount': amt})
            if current_tx: transactions.append(current_tx)
    return transactions, accounts_seen

# --- COMMANDS ---

def cmd_init():
    os.makedirs('ledger', exist_ok=True)
    files = {
        'ledger/main.beancount': 'include "accounts.beancount"\ninclude "opening-balances.beancount"\ninclude "transactions.beancount"\n',
        'ledger/accounts.beancount': '; Chart of Accounts\n2025-04-01 open Assets:IN:Bank:Current\n',
        'ledger/opening-balances.beancount': '; Opening Balances as of 2025-04-01\n',
        'ledger/transactions.beancount': '; Current Year Transactions\n'
    }
    for path, content in files.items():
        if not os.path.exists(path):
            with open(path, 'w') as f:
                f.write(content)
            print(f"Created {path}")
    print("✅ Beancount workspace initialized.")

def cmd_report(files):
    transactions, _ = parse_beancount(files)
    balances = defaultdict(float)
    for tx in transactions:
        for entry in tx['entries']:
            balances[entry['account']] += entry['amount']
    
    # Rolled balances
    rolled = defaultdict(float)
    for acc, bal in balances.items():
        parts = acc.split(':')
        for i in range(1, len(parts) + 1):
            parent = ':'.join(parts[:i])
            rolled[parent] += bal
            
    print("--- RECONCILIATION ---")
    print(f"Assets: {rolled['Assets']:.2f}")
    print(f"Liabilities: {rolled['Liabilities']:.2f}")
    print(f"Equity: {rolled['Equity']:.2f}")
    print(f"Income: {rolled['Income']:.2f}")
    print(f"Expenses: {rolled['Expenses']:.2f}")
    
    net_profit = -rolled['Income'] - rolled['Expenses']
    print(f"\nNet Profit: {net_profit:.2f}")
    print(f"Balance Sheet Check: {rolled['Assets'] + rolled['Liabilities'] + rolled['Equity'] + net_profit:.2f} (Should be 0)")

def cmd_export(files, format_type):
    transactions, accounts = parse_beancount(files)
    
    if format_type == 'csv':
        with open('export_ledger.csv', 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['Date', 'Payee', 'Narration', 'Account', 'Amount', 'Currency'])
            writer.writeheader()
            for tx in transactions:
                for entry in tx['entries']:
                    writer.writerow({
                        'Date': tx['date'], 'Payee': tx['payee'], 'Narration': tx['narration'],
                        'Account': entry['account'], 'Amount': entry['amount'], 'Currency': 'INR'
                    })
        print("✅ Exported to export_ledger.csv")

    elif format_type == 'tally':
        # Tally Masters
        env_m = ET.Element('ENVELOPE')
        body_m = ET.SubElement(env_m, 'BODY')
        req_data_m = ET.SubElement(ET.SubElement(body_m, 'IMPORTDATA'), 'REQUESTDATA')
        for acc in sorted(list(accounts)):
            msg = ET.SubElement(req_data_m, 'TALLYMESSAGE')
            ldr = ET.SubElement(msg, 'LEDGER', {'NAME': acc, 'ACTION': 'Create'})
            ET.SubElement(ldr, 'NAME').text = acc
            ET.SubElement(ldr, 'PARENT').text = get_tally_group(acc)
        with open('Tally_Masters.xml', 'w') as f: f.write(prettify(env_m))
        
        # Tally Vouchers
        env_v = ET.Element('ENVELOPE')
        body_v = ET.SubElement(env_v, 'BODY')
        req_data_v = ET.SubElement(ET.SubElement(body_v, 'IMPORTDATA'), 'REQUESTDATA')
        for tx in transactions:
            msg = ET.SubElement(req_data_v, 'TALLYMESSAGE')
            vch = ET.SubElement(msg, 'VOUCHER', {'VCHTYPE': 'Journal', 'ACTION': 'Create'})
            ET.SubElement(vch, 'DATE').text = tx['date'].replace('-', '')
            ET.SubElement(vch, 'NARRATION').text = f"{tx['payee']} - {tx['narration']}"
            for entry in tx['entries']:
                le = ET.SubElement(vch, 'ALLLEDGERENTRIES.LIST')
                ET.SubElement(le, 'LEDGERNAME').text = entry['account']
                ET.SubElement(le, 'ISDEEMEDPOSITIVE').text = 'Yes' if entry['amount'] > 0 else 'No'
                ET.SubElement(le, 'AMOUNT').text = str(-entry['amount'])
        with open('Tally_Vouchers.xml', 'w') as f: f.write(prettify(env_v))
        print("✅ Exported to Tally_Masters.xml and Tally_Vouchers.xml")

    elif format_type == 'zoho':
        with open('Zoho_Journals.csv', 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Journal Date', 'Notes', 'Account Name', 'Debit', 'Credit', 'Status'])
            for tx in transactions:
                notes = f"{tx['payee']} - {tx['narration']}"
                for entry in tx['entries']:
                    debit = entry['amount'] if entry['amount'] > 0 else ""
                    credit = abs(entry['amount']) if entry['amount'] < 0 else ""
                    writer.writerow([tx['date'], notes, entry['account'], debit, credit, 'Published'])
        print("✅ Exported to Zoho_Journals.csv")

    elif format_type == 'orez':
        with open('Orez_Journals.csv', 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Date', 'Description', 'Account', 'Debit', 'Credit'])
            for tx in transactions:
                desc = f"{tx['payee']} - {tx['narration']}"
                for entry in tx['entries']:
                    debit = entry['amount'] if entry['amount'] > 0 else ""
                    credit = abs(entry['amount']) if entry['amount'] < 0 else ""
                    writer.writerow([tx['date'], desc, entry['account'], debit, credit])
        print("✅ Exported to Orez_Journals.csv")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: main.py [init|report|export] [--format csv|tally|zoho|orez]")
        sys.exit(1)
    
    cmd = sys.argv[1]
    ledger_files = ['ledger/opening-balances.beancount', 'ledger/transactions.beancount', 'ledger/fy25-26.beancount']
    
    if cmd == 'init':
        cmd_init()
    elif cmd == 'report':
        cmd_report(ledger_files)
    elif cmd == 'export':
        fmt = 'csv'
        if '--format' in sys.argv:
            fmt = sys.argv[sys.argv.index('--format') + 1]
        cmd_export(ledger_files, fmt)
