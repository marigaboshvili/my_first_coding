# # # savarjishoN1
# # #  მოცემულია სიტყვა "ABCD". დაბეჭდე ყველა შესაძლო ვარიანტი და **დაითვალე** რამდენია სულ რაოდენობრივად (უნდა დააბრუნო რიცხვი)
# #  word = "ABCD"
#  import itertools

#   word = "ABCD"

 # # ყველა პერმუტაცია ვქმნით
 #  permutations = list(itertools.permutations(word))

 # # თითოეული ვარიანტის დაბეჭდვა
 # for p in permutations:
 #     print(''.join(p))
#
 # პერმუტაციების რაოდენობის დათვლა
  # print("სულ ვარიანტია:", len(permutations))

# სავარჯიშოN3

#2 იპოვე მომდევნო კვირის პირველი სამშაბათი, საწყისი თარიღი არის დღევანდელი დღე (ხელით არ გაწეროთ თარიღი)

# import datetime
#
# today = datetime.date.today()
# today_weekday = today.weekday()  # ორშაბათი = 0, სამშაბათი = 1, ...
#
# # სამშაბათი არის 1
# target_weekday = 1
#
# # დღის სხვაობა
# days_ahead = (target_weekday - today_weekday + 7) % 7
# if days_ahead == 0:
#     days_ahead = 7  # თუ დღეს სამშაბათია, შემდეგი სამშაბათი იქნება 7 დღეში
#
# next_tuesday = today + datetime.timedelta(days=days_ahead)
#
# print("მომდევნო სამშაბათია:", next_tuesday)

# # სავარჯიშოN3
# # დაადგინე, არის თუ არა შეყვანილი წელი ნაკიანი, მომხმარებელს შემოჰყავს მხოლოდ წელი და ვეუბნებით არის თუ არა ნაკიანი
#
#
# import calendar
#
# myinput = int(input("შეიყვანე წელი: "))
#
# if calendar.isleap(myinput):
#     print(f"{myinput} წელი არის ნაკიანი.")
# else:
#     print(f"{myinput} წელი არ არის ნაკიანი.")

# სავარჯიშოN4
# დაითვალე რამდენი კვირაა დარჩენილი ახალ წლამდე, საწყისი თარიღი არის დღევანდელი დღე (ხელით არ გაწეროთ თარიღი)
# import datetime
#
# # დღევანდელი თარიღი
# today = datetime.date.today()
#
# # ვიღებთ შემდეგ წელს
# next_year = today.year + 1
#
# # შემდეგი ახალი წელი — 1 იანვარი
# new_year = datetime.date(next_year, 1, 1)
#
# # დღეების სხვაობა
# days_remaining = (new_year - today).days
#
# # კვირებად გადაყვანა
# weeks = days_remaining // 7
# days = days_remaining % 7
#
# # შედეგი
# print(f"ახალ წლამდე დარჩენილია {weeks} კვირა და {days} დღე.")

# # სავარჯიშოN5
#
# # შექმენი ყველა 3-ელემენტიანი კომბინაცია სიიდან \[1,2,3,4,5] (itertools-ის გამოყენებით)
# import itertools
#
# items = [1, 2, 3, 4, 5]
#
# combinations = list(itertools.combinations(items, 3))
#
# for combo in combinations:
#     print(combo)
#
# print("კომბინაციების რაოდენობაა:", len(combinations))

# # სავარჯიშო N6
# # მიიღე ყველა კომბინაცია "XYZ"-ის სიმბოლოებით სიგრძე 1-დან 3-მდე
# # მაგალითი: X, Y, Z, XY, XZ, YZ, XYZ უნდა მივიღოთ მსგავსი შედეგი.
# import itertools
#
# chars = ['X', 'Y', 'Z']
#
# # 1-დან 3-მდე სიგრძის კომბინაციები
# for r in range(1, 4):
#     for p in itertools.permutations(chars, r):
#         print(''.join(p))
