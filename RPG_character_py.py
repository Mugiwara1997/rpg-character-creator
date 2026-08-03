**criando um personagem de rpg em python**

full_dot = '●'
empty_dot = '○'

def create_character(name, force, intelligence, carism):

   
    if not isinstance(name, str):
        return 'The character name should be a string'

    if len(name) == 0:
        return 'The character should have a name'
    
    if len(name) > 10:
        return 'The character name is too long'
    
    if ' ' in name:
        return 'The character name should not contain spaces'
    
    
    if type(force) is not int or type(intelligence) is not int or type(carism) is not int:
        return 'All stats should be integers'
    
    if force < 1 or intelligence < 1 or carism < 1:
        return 'All stats should be no less than 1'
    
   
    if force > 4 or intelligence > 4 or carism > 4:
        return 'All stats should be no more than 4'

   
    if force + intelligence + carism != 7:
        return 'The character should start with 7 points'

   
    str_line = f"STR {full_dot * force}{empty_dot * (10 - force)}"
    int_line = f"INT {full_dot * intelligence}{empty_dot * (10 - intelligence)}"
    cha_line = f"CHA {full_dot * carism}{empty_dot * (10 - carism)}"

   
    return f"{name}\n{str_line}\n{int_line}\n{cha_line}"