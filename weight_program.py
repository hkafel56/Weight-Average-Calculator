# define a list of weight

weights = [10.0,9.9,10.1,10.05]
print(weights)
# calculating average
total = 0
for i in weights:
    total = total + i
average = total/len(weights)
# display the average
print('Average = ', average)
print('Average = ', format(average, '.2f'))

