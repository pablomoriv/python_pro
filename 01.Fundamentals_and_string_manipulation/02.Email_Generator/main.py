# Corporate email generator system
print('*** Corporate Email Generator ***')

# Get and normalize user input
full_name = input('Full Name: ').strip().lower().split()
company_name = input('Company Name: ').strip().lower().split()
domain = input('Domain Extension: ').strip().lower().lstrip('.')

# Build and display corporate email
email = f'{".".join(full_name)}@{"".join(company_name)}.{domain}'

print(f'''Generated Corporate Email:
{email}''')
