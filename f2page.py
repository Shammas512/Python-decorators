electricSwitch = True
def workingsystem(fx):
    
    if electricSwitch:
        fx()
    else:
         print("Switch is onn")
    
@workingsystem
def replaceparts():
    print("Parts is changed")
replaceparts() 

@workingsystem
def repairpart():
    print("Your part is repaired")
repairpart()