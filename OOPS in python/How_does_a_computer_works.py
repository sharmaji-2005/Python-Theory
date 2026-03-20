input_a = False
input_b = False
output = False

def And_gate(input_a,input_b):
    #And Gate
    if input_a and input_b:
        output=True
        return output
    else:
        return False

def Nand_gate(input_a,input_b):
    if not And_gate(input_a,input_b):
        output=True
        return output
    else:
        return False

def Or_gate(input_a,input_b):
    if Nand_gate(not input_a,not input_b):
        output=True
        return output
    else:
        return False

def Xor_gate(input_a,input_b):
    if And_gate(Or_gate(input_a,input_b),Nand_gate(input_a,input_b)):
        output=True
        return output
    else:
        return False


def main():
    output = Xor_gate(input_a,input_b)
    print("Input A =",input_a)
    print("Input B =",input_b)
    print("Output =",output)

if __name__ == "__main__":
    main()