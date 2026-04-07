import matplotlib.pyplot as k
import numpy
xcode=numpy.array([10,20,30,40,50])
ycode=numpy.array([5,7,2,3,9])

k.xlabel('MONTHS')
k.ylabel('STUDENTS')
k.title('BAR GRAPH OR WAR IN IRAN')
k.bar(xcode,ycode)
#k.pie(xcode)
k.show()