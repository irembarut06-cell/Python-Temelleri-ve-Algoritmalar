def dolar(TL):
    return(TL/40)
#dolar=lambda TL:TL/40    yukarıdaki ile aynı sadece tek satır.
while True:
     TL=int(input("please enter the TL"))
     if (TL==0):
         break
     print(TL,"Turkish liras",dolar(TL),"Dolar")
