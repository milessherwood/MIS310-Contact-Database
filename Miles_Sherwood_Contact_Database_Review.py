# MIS 310 - Contact Database Quality Review
# Files: contacts.csv and contact-states.csv (keep in this script's folder)
import pandas as pd
from pathlib import Path

folder = Path(__file__).resolve().parent

# Part A: load and inspect the contact information
contacts = pd.read_csv(folder / 'contacts.csv', index_col='email')
print('PART A - FIRST THREE CONTACTS')
print(contacts.head(3).to_string())
print('\nPART A - LAST THREE CONTACTS')
print(contacts.tail(3).to_string())
print('\nPART A - ROW AND COLUMN COUNTS')
print('Rows (len):', len(contacts))
print('Shape:', contacts.shape)
print('\nPART A - DATAFRAME INFO')
contacts.info()

# Part B: select, sort, and filter
print('\nPART B - SELECTED COLUMNS')
print(contacts[['first', 'last', 'phone']].to_string())
print('\nPART B - SORT BY LAST NAME, THEN FIRST NAME')
sorted_contacts = contacts.sort_values(by=['last', 'first'])
print(sorted_contacts.to_string())
print('\nPART B - CONTACTS NAMED DAN')
dan_contacts = contacts[contacts['first'] == 'Dan']
print(dan_contacts.to_string())
print('\nPART B - MISSING PHONE NUMBERS')
missing_phones = contacts[contacts['phone'].isna()]
print(missing_phones.to_string())
print('Number missing phones:', len(missing_phones))

# Part C: update, delete, and add records
print('\nPART C - BEFORE UPDATES: RECORD COUNT:', len(contacts))
update_email = 'tessbijon@bijon.com'
if update_email in contacts.index:
    contacts.loc[update_email, 'phone'] = '555-1233'
    print('Phone update: completed for', update_email)
else:
    print('Phone update NOT performed: email absent from contacts.csv:', update_email)

delete_email = 'tessbijon@gmail.com'
if delete_email in contacts.index:
    contacts = contacts.drop(index=delete_email)
    print('Deleted:', delete_email)
else:
    print('Delete not needed; email absent:', delete_email)

contacts.loc['stefsmith@gmail.com'] = ['Stef', 'Smith', '801-555-9876']
print('Added: stefsmith@gmail.com')
print('\nPART C - UPDATED CONTACTS')
print(contacts.to_string())
print('Record count after:', len(contacts))
print('Deleted email still exists:', delete_email in contacts.index)
print('New contact exists:', 'stefsmith@gmail.com' in contacts.index)
print('Requested phone update verified:', update_email in contacts.index and contacts.loc[update_email, 'phone'] == '555-1233')

# Part D: join state information by email
states = pd.read_csv(folder / 'contact-states.csv', index_col='email')
print('\nPART D - STATE DATA')
print(states.to_string())
left_join = contacts.join(states)
print('\nPART D - LEFT JOIN (DEFAULT)')
print(left_join.to_string())
missing_states = left_join[left_join['state'].isna()]
print('\nPART D - CONTACTS WITH MISSING STATE')
print(missing_states.to_string())
print('Number missing states:', len(missing_states))
inner_join = contacts.join(states, how='inner')
print('\nPART D - INNER JOIN')
print(inner_join.to_string())
print('Left join count:', len(left_join))
print('Inner join count:', len(inner_join))
