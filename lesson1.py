# # def user_settings(**kwargs):
# #     if 'name' not in kwargs or 'age' not in kwargs:
# #             print("Invalid user")
# #     else:
# #         print(f'name: {kwargs["name"]}')
# #         print(f'age: {kwargs["age"]}')
# #         print(f'city: {kwargs["city"]}')
# # user_settings(name='elida',age=18,city='bishkek')
#
# #
# # def process_data(*args, **kwargs):
# #     if 'mode' in kwargs:
# #         if kwargs['mode'] == 'sum':
# #             print(sum(args))
# #         elif kwargs['mode'] == 'max':
# #             print(max(args))
# #     else:
# #          print('Mode not set')
# #
# # process_data(1,2,3,21,22,4,mode='sum')
# # process_data(1,2,3,21,22,4)
# # process_data(1,5,9,2,6,2,8,2,mode='max')
# # process_data(1,5,9,2,6,2,8,2)
# # process_data(1,5,9,2,6,2,8,2,mode='max')
# # process_data(18,54,98,24,6,29,8,21,mode='sum')
#
#
#
#
#
# #
# # def num1(a,b):
# #     return a+b
# #
# # n1=int(input())
# # n2=int(input())
# # result=num1(n1,n2)
# # print(result)
# #
# #
# #
# # def fan(z1,z2):
# #     global a
# #     a=22222222
# #     b=23
# #     print(locals(),'\n',globals())
# # mn=[1,2,3,]
# # fan()
#
#
#
#
#
# # try except каталар мн иштоо
# #
# # try:  # попытка
# #     list=10
# #     print(list/2)
# #
# # except NameError:
# #     print('произошла ошибка')
# #
# # except ZeroDivisionError:
# #     print("10 не делится на 0 ошибка надо ввести подабаяющие значение")
#
#
#
#
# #
# # try:
# #     a=10
# #     b=20
# #     print(a+c)
# # except NameError:
# #     print('ошибка не правильное переменное ')
#
# #
# # try:
# #     nums = [1,2,2,5,]
# #     nums.remove(2)
# #     print(nums)
# #
# # except NameError:
# #     print("ошибка  в принт")
# #
# # except AttributeError:
# #     print('не правильный метод')
# #
# # except ValueError:
# #     print("ошибка")
#
#
#
#
# #
# # try:
# #    a=int(input("ведите первое число"))
# #    b=int(input("ведите первое число"))
# #    print(a/b)
# #
# # except ZeroDivisionError:
# #     print('Ошибка ! число не делится на 0. Нужно ввести другое значение ')
# # #
# #
# # try:
# #     age=int(input('ведите возраст'))
# #     if age<0:
# #         print(" Ошибка!возраст не должен быть отрицательным")
# #     else:
# #         print("Ваш возраст:",age)
# #
# # except ValueError:
# #     print("Ошибка:нужно вести число!")
# #
#
#
#
# #
# # try:
# #     nums =[1,34,5]
# #     nums.remove(2)
# #     print(nums)
# #
# # except ValueError:
# #     print('в списке нет число 2')
#
# #
# # try:
# #     age=int(input("enter your age"))
# #     if age<0:
# #         print('возраст не может быть отрицательным')
# #     elif age>18:
# #         print("совершеннолетний")
# #     else:
# #         print("не совершеннолетний")
# #
# # except ValueError:
# #     print('Ошибка нужно вести только число')
#
#
#
# #
# # try:
# #     a = float(input('ведите первое число'))
# #     b = float(input('ведите первое число'))
# #     if a > b:
# #         print('минимум', a)
# #     else:
# #         print("минимум", b)
# #
# # except ValueError:
# #     print("здесь нужно вести только число")
#
#
#
#
# def safe_divide(a, b):
#     try:
#         result = a / b
#     except ZeroDivisionError:
#         print("Деление на ноль")
#     except TypeError:
#         print("Неверный тип данных")
#     else:
#         print(result)
#
# safe_divide(10, 2)
# safe_divide(10, 0)
# safe_divide(10, "2")








#
#
# def string_to_int(text):
#     if not isinstance(text, str):
#         print("Нельзя преобразовать в число")
#         return
#
#     try:
#         number = int(text)
#     except ValueError:
#         print("Нельзя преобразовать в число")
#     else:
#         if number > 100:
#             print("Большое число")
#         else:
#             print(number)
#
#
# string_to_int("50")
# string_to_int("150")
# string_to_int("abc")
# string_to_int(5)
