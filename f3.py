electricSwitch = True
def workingsystem(fx):
    def wrapper():
        if electricSwitch:
            fx()
        else:
            print("Switch is onn")
    return wrapper

@workingsystem
def replaceparts():
    print("Parts is changed")
replaceparts() 

@workingsystem
def repairpart():
    print("Your part is repaired")
repairpart()