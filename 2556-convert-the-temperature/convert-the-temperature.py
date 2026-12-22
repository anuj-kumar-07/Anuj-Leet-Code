class Solution(object):
    def convertTemperature(self, celsius):   
        r = [0.0, 0.0]
        r[0] = celsius + 273.15
        r[1] = celsius * 1.80 + 32.00
        return r
        