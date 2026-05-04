''' my-stats.py '''

# ----------------------- Dispersion
def getDispersion1(L):
    return getMax(L) - getMin(L)

def getMax(L):
    maxSoFar = L[0]
    for number in L:
        if number > maxSoFar:
            maxSoFar = number
    return maxSoFar

def getMin(L):
    minSoFar = L[0]
    for number in L:
        if number < minSoFar:
            minSoFar = number
    return minSoFar

# ----------------------- Mean (average)
def getMean1(L):
    return sum(L) / len(L)

def getMean2(L):
    return getSum(L) / getLength(L)

def getSum(L):
    total = 0
    for number in L:
        total += number
    return total

def getLength(L):
    length = 0
    for item in L:
        length += 1
    return length

# ---------------------- Median
def getMedian(L):
    # Make a sorted COPY of the list.
    # Don't want to change L
    L1 = sorted(L)
    
    if getLength(L1) % 2 == 1:
        # List has Odd length
        middleIndex = getLength(L1) // 2
        return L1[middleIndex]
    else:
        # List has Even Length
        middleIndexL = getLength(L1) // 2 - 1
        middleIndexR = getLength(L1) // 2
        
        middleL = L1[middleIndexL]
        middleR = L1[middleIndexR]
        
        median = (middleL + middleR) / 2
        return median

# ---------------------- Mode
def getMode(L):
    # count how many times each item appears in the list. Save counts in a dict
    countDict = {}
    for item in L:
        if item in countDict:
            countDict[item] += 1 # Add 1 to the item's count
        else:
            countDict[item] = 1 # Put this item into the dict with a count of 1
    
    # Find the largest count        
    maxCount = max(countDict.values())
    
    # Find all items that have that largest count
    #modeList = [] # this is the result that we will return at the end
    #for item, count in countDict.items():
    #   if count == maxCount:
    #        modeList.append(item)
    
    modeList = [item for item, count in countDict.items() if count == maxCount]
            
    # return the list that has the mode
    return modeList

def main():
    quakes = [20, 32, 21, 26, 33, 22, 18]
    
    print(f'Data: {quakes}')
    print()
    
    print(f'Max: {getMax(quakes)}')
    print(f'Min: {getMin(quakes)}')
    print(f'Dispersion: {getDispersion1(quakes)}')
    print()
    
    print(f'Sum: {getSum(quakes)}')
    print(f'Length: {getLength(quakes)}')
    print(f'Mean: {getMean2(quakes)}')
    print()
    
    print(f'Median: {getMedian(quakes)}')
    print(f'Mode: {getMode(quakes)}')
    
main()