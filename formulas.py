#factors
def factors(a) -> list:
    #for loop
    factors = []
    for i in range(1,a+1):
        num = a%i
        if num == 0.0:
            factors.append(i)
        else:
            continue
    return factors            


def primefactorisation(a : int,primelist : bool) -> list|str :
    n = 1
    final_output = []
    remain = a
    while True:
        k = [1,n]
        factor_n = factors(n)
        if k == factor_n: 
            remainder = remain % n
            if remainder == 0:
                quetiont = remain/n
                if quetiont.is_integer():
                    if quetiont == 1: 
                        final_output.append(n)
                        
                        break
                    else:
                        final_output.append(n) 
                        remain = quetiont
            else:
                n += 1            
        else:
            n += 1                    
    if primelist:
        final = ""
        length = len(final_output) 
        factor = final_output
        for i in range(length):
            if i ==  (length-1):
                final += f"{factor[i]}"
                break
            else:
                final += f"{factor[i]} x "
        
        return final
    else:
        return final_output

def primefinpower(a : int,in_str : bool) -> dict|str :
    factor = primefactorisation(a,False)
    fact_set = set(factor)
    dict = {}
    
    for i in fact_set:
        x = factor.count(i)
        dict[f"{i}"] = x
    if in_str:
        powers = ""
        for i in dict:
            powers += f"{i}^{dict[i]}, "
        
        return powers    
    else:
        return dict
    


    

