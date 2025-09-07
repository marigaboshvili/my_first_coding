# N1 დაწერეთ პაროლის გენერატორი.
# დავალების შესრულებაში დაგეხმარებათ: random მოდული, while ან for ციკლი, list,
# სტრიქონის ფორმატირება.
# input ის მეშვეობით უნდა შეგვეძლოს მითითება რა სიგრძის პაროლი გვინდა და რა
# სიმბოლეობიდან გენერირდება იგი: პაროლის სიგრძეს ირჩევს მომხმარებელი, უნდა თუ
# არა სიმბოლოები, რიცხვები, დიდი/პატარა ასოები (ლათინურად) თუ ქართულს შემოიტანს
# უნდა დაუწერო რომ “შეიყვანე მხოლოდ ლათინური ასოები”
# import random
# import string
#
# # მომხმარებლისგან პარამეტრების მიღება
# length = int(input("შეიყვანე პაროლის სიგრძე: "))
#
# include_lower = input("გინდა პატარა ლათინური ასოები? (კი/არა): ").strip().lower() == "კი"
# include_upper = input("გინდა დიდი ლათინური ასოები? (კი/არა): ").strip().lower() == "კი"
# include_digits = input("გინდა რიცხვები? (კი/არა): ").strip().lower() == "კი"
# include_symbols = input("გინდა სიმბოლოები? (მაგ: @#$!) (კი/არა): ").strip().lower() == "კი"
#
# # სიმბოლოების ნაკრების შექმნა
# characters = ""
#
# if include_lower:
#     characters += string.ascii_lowercase
# if include_upper:
#     characters += string.ascii_uppercase
# if include_digits:
#     characters += string.digits
# if include_symbols:
#     characters += string.punctuation
#
# # თუ არცერთი არ აირჩია
# if not characters:
#     print("უნდა აირჩიო მინიმუმ ერთი ტიპის სიმბოლო.")
# else:
#     # პაროლის გენერაცია
#     password = ''.join(random.choice(characters) for _ in range(length))
#     print("შენი პაროლია:", password)
today = datetime.today()
new_year= datetime(today.year+1,1,1)
days_left = (new_year-today).days
print(f"ახალ წლამდე დარჩენილი დღეებია:{days_left}")

