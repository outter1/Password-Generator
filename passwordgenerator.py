import random #import this module to use random functions
import string #import this module to use string constants


def gerar_senha(tamanho=12, usar_maiusculas=True, usar_minusculas=True, usar_digitos=True, usar_simbolos=True):
    caracteres = ""
    
    if usar_maiusculas:
        caracteres += string.ascii_uppercase
    if usar_minusculas:
        caracteres += string.ascii_lowercase
    if usar_digitos:
        caracteres += string.digits
    if usar_simbolos:
        caracteres += string.punctuation
        
    if not caracteres:
        raise ValueError("Pelo menos um tipo de caractere deve ser selecionado.")

    senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
    return senha

print("---------------  Password Generator ---------------")
tamanho = int(input("Digite o tamanho da senha (padrão 12): ") or 12)
usar_maiusculas = input("Incluir letras maiúsculas? (s/n, padrão s): ").lower() != 'n'
usar_minusculas = input("Incluir letras minúsculas? (s/n, padrão s): ").lower() != 'n'
usar_digitos = input("Incluir dígitos? (s/n, padrão s): ").lower() != 'n'
usar_simbolos = input("Incluir símbolos? (s/n, padrão s): ").lower() != 'n'
senha_gerada = gerar_senha(tamanho, usar_maiusculas, usar_minusculas, usar_digitos, usar_simbolos)
print(f"Senha gerada: {senha_gerada}")