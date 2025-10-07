import random

def veletlen():
    i=1
    while (i<=10):
        vel=random.randint(20,100) 
        print(vel)
        i+1
    print(i)

veletlen()

def eremdobas():
    i=0
    fej_db=0
    írás_db=0
    while(i<20):
        vel=random.randint(0,1)
    if (vel==0):
        print("Fej", end=(" , "))
        fej_db+=1
    else:
        print("Írás", end=(" , ") )
        írás_db+=1
    i+1
    print("", end="\n")
    print(f"Fejek száma:{fej_db}")
    print(f"Írás száma:{írás_db}")

eremdobas()

def hormerseklet():
    nap=88
    ossz=0

    while(nap<88):
        kabát=random.randint(-60,15)
        print(kabát,end=(" , "))
    
    
    if(kabát>0):
        fagypon_fölött+=1
    
    i+=1
    ossz+=fagypon_fölött
    
    print("", end="\n")
    print(f"Fagypont feletti napok száma:{fagypon_fölött}")
   
hormerseklet()