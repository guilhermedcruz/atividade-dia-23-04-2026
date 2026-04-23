import os
os.system("cls")

matricula = 20072311
senha = str(input("Registre uma senha: "))

#Calculo inss
def calculando_inss(Salario):
    if Salario == 1518.00:
        return Salario * 0.075
    if Salario <= 2793.00:
        return (1518.00 * 0.075) + (Salario - 1518.00) *0.09
    if Salario <= 4190.83:
        return(1518 * 0.075) + (1275.88 * 0.09) + (Salario - 2793.00)* 0.12
    if Salario <= 8157.41:
        return (1518 * 0.075) + (1275.88 * 0.09) + (Salario - 2793.00 )* 0.14
    else:
        return 951.62

#Calculo irrf
def Calculo_IRRF(Base):
    if  Base<= 2428.80:
        return 0
    elif Base <= 2826.65:
        return Base * 0.075
    elif Base <= 3751.05:
        return Base * 0.15
    elif Base <= 4664.68:
        return Base * 0.225
    else:
        return Base * 0.275
#Inicio do Sistema


print("\n==== Logando Usuario ====")
Solicitando_Matricula =int(input("Insira a sua matricula: "))
Solicitando_Senha =str(input("Insira a senha registrada: ")) 

if Solicitando_Matricula == matricula and Solicitando_Senha == senha:
    print("Acessando!...")
else:
  print("Acesso Negado!...")
  exit()

Salario =float(input("Digite seu salario atual: "))
Solicitando_Vale_Transporte =input("Deseja Vale transporte(s,n): ")
Solicitando_vale_refeição =int(input("Digite o valor do vale refeição: "))
Solicitando_Depedentes =int(input("Digite a quantidade de depedentes da impressa: "))
Solicitando_Nome = str(input("Digite seu nome completo: "))
#Calculos do Resto

#Inss
inss = calculando_inss(Salario)

#Irrf 
Base_irrf = Salario - inss
irrf = Calculo_IRRF(Base_irrf)

#Vale transporte
if Solicitando_Vale_Transporte == "s":
    desconto_Vt = Salario * 0.06
else: 
    desconto_Vt = 0

#Desconto Vale refeição
desconto_Refeição = Solicitando_vale_refeição * 0.20

#Plano de saude
desconto_saude = Solicitando_Depedentes * 150

#Salario liquido
Salario_Liquido = Salario - inss - irrf - desconto_Vt - desconto_Refeição - desconto_saude


#Final Do Sistema
print(f"""
     |=============================== Dados do usuario ==============================================
     |Salario Bruto: R${Salario:.2f}                                                                 
     | Irrf: R${irrf:.2f}                                                                            
     | Desconto vale refeição:R${desconto_Refeição}                                                  
     | Plano de vida:R${desconto_saude}                                                              
     | Salario Liquido:R${Salario_Liquido}                                                           
     |Nome completo: {Solicitando_Nome}                                                                                              
     |                                                                                               
     |===============================================================================================
     """)                                                                                           

