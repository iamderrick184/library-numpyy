import matplotlib.pyplot as m
import numpy

xcode=numpy.array(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sept','Oct','Nov','Dec'])
ycode=numpy.array([5,50,5,20,25,30,20,60,45,10,55,40])

m.xlabel('MONTHS OF THE YEAR')
m.ylabel('RAINFALL IN MILIMETERS')
m.title('BAR GRAPH SHOWING RAINFALL RECIEVED IN KAMPALA')

m.bar(xcode,ycode)
m.plot(xcode,ycode)
m.show()