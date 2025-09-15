def setup(bot):
    pass

def convert_to_base(number, base):
    if not 2 <= base <= 36:
        return "Base must be between 2 and 36"
    
    if number == 0:
        return "0"
    
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    result = ""
    
    while number > 0:
        remainder = number % base
        result = digits[remainder] + result
        number //= base
    
    return result


Haken = "<@343307778418540544>"
Alex = "<@456902383335899148>"
LogBot = "<@1092072384426692698>" #Lui même
H4KEN = "<@1155912123835240568>"

# ServSoloBOT
# Channel ids
class channel :
    general = 386238393224265749 ;
    admin = 1218879430764789870 ;


class role :
    admin : 386238506588045314 ;