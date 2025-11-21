#List of sales
Sale_list=[50, 75, 150, 125, 100]

#List of days
Week_list=['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']

maxSales = max(Sale_list)

max_index = Sale_list.index(maxSales)

maxSalesDay = Week_list[max_index]

print(f'The Max sales is $ {maxSales}')
print(f'The Max Sales Day is {maxSalesDay}')