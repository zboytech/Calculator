print('===================')
print(' Area Calculator😎')
print('===================')
print('1: Square')
print('2: Rectangle')
print('3: Triangle')
print('4: Circle')
answer = str(input('Whch shape do you want to calculate the area of? '))
if answer == 'Square' or answer == 'square' or answer == '1':
  side = float(input('What is the length of the side?  '))
  measurement = str(input('What is the unit of measurement you are using?  '))
  area = side * side
  print(f'The area of your square is {area}{measurement}')
elif answer == 'Rectangle' or answer =='rectangle' or answer == '2':
  length = float(input('What is the length of your rectangle? '))
  width = float(input('What is the width of your rectangle? '))
  measurement = str(input('What is the unit of measurement you are using?  '))
  area = length * width
  print(f'The area of your rectangle is {area}{measurement}')
elif answer == 'Triangle' or answer == 'triangle' or answer == '3':
  height = float(input('What is the height of your triangle?  '))
  base = float(input('What is the base of your triangle?  '))
  measurement = str(input('What is the unit of measurement you are using?  '))
  area = (height * base) / 2
  print(f'The area of your triangle is {area}{measurement}')
elif answer == 'Circle' or answer == 'circle' or answer == '4':
  radius = float(input('What is the radius of the circle? '))
  measurement = str(input('What is the unit of measurement you are using?  '))
  r2 = radius * radius
  area = 3.14 * r2
  print(f'The area of your circle is {area}{measurement}')
  