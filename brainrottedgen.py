class employee:
    def __init__(self) :
        print('EMPLOYEEEEE CREATED')
    def __del__(self):
        print("DESTRUCTOR CALLED")
def Create_obj():
    print("MAKING OBJECT........")
    obj = employee()
    print("FUNCTION end.........")
    return obj 
print("Calling Create_obj()function.......")
obj = Create_obj()
print("MISSION ACOMPILISHED GTA 6 REALEASED")