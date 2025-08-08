# to prevent repeat the same code
# reuseability
# encapsulation 

def calculateSalary(bonus, deduction = 0):  # deduction is optional and bonus is mandatory
    return 5000 + bonus - deduction

emplpyee1 = calculateSalary(200, 0)
emplpyee2 = calculateSalary(100, 100)
emplpyee3 = calculateSalary(350, 50)

print(emplpyee1, emplpyee2, emplpyee3)