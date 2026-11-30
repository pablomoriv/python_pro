# Unique ID Generator
from random import randint

print('*** Unique ID Generator System ***')
first_name = input('First name: ').strip()
first_name_initials = first_name[0:2].upper()
last_name = input('Last name: ').strip()
last_name_initials = last_name[0:2].upper()
birth_year = input('Birth year (YYYY): ').strip()
birth_year_last_two = birth_year[-2:]

# Generate a 4 digit random number
random_number = randint(0, 9999)

# Generating Unique ID
unique_id = f'{first_name_initials}{last_name_initials}{birth_year_last_two}{random_number}'

# DEBUG: Temporary print to verify sliced values (remove before final commit)
print(f'[DEBUG] {first_name_initials=}, {last_name_initials=}, {birth_year_last_two=}, {random_number=}, {unique_id=}')
