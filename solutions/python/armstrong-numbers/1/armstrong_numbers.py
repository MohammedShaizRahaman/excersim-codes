def is_armstrong_number(number):
  length_of_number = len(str(number))
  armstrong = 0
  for x in str(number):
        armstrong_finder = int(x) ** int(length_of_number)
        armstrong += armstrong_finder 
  if armstrong == number:
    return True
  else:
    return False

is_armstrong_number(153)