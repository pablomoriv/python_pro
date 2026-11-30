# Unique ID Generator

print('*** Unique ID Generator System ***')
first_name = input('Enter your first name: ').strip()
first_name_initials = first_name[0:2].upper()
last_name = input('Enter your last name: ').strip()
last_name_initials = last_name[0:2].upper()
birth_year = input('Enter your birth year: ').strip()
birth_year_last_two = birth_year[-2:]

# DEBUG: Temporary print to verify sliced values (remove before final commit)
print(f'[DEBUG] {first_name_initials=}, {last_name_initials=}, {birth_year_last_two=}')
