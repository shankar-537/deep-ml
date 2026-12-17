def von_neumann(flips, p):
    
    bits=[]
    l = len(flips)

    for k in range(0,l-1,2):
        i = flips[k] 
        j = flips[k+1]
        if(i==1 and j==0):
            bits.append(1)
        elif(i==0 and j==1):
            bits.append(0)
        else:
            continue
    
    expected_flips = 1/(p*(1-p))

    return (bits, expected_flips)