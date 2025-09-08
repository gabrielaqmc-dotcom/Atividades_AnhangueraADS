"""# cadastrar notas do aluno
n1 = float(input('Digite a primeira nota do aluno: '))
n2 = float(input('Digite a segunda nota do aluno: '))
n3 = float(input('Digite a terceira nota do aluno: '))
n4 = float(input('Digite a quarta nota do aluno:'))

# armazenar as notas em lista
notas = [n1, n2, n3, n4]
print ('As notas obtidas pelo aluno ao longo do semestre foram {}'.format(notas))

# média das notas obtidas
media_notas = sum(notas)/len(notas)
print ('A média obtida pelo aluno foi {:.0f}'.format(media_notas))

# condições para aprovação
if media_notas < 7:
    print ('O aluno está reprovado')
else:
    print ('O aluno foi aprovado') """

# cadastrar notas do aluno
n1 = float(input('Digite a primeira nota do aluno: '))
n2 = float(input('Digite a segunda nota do aluno: '))
n3 = float(input('Digite a terceira nota do aluno: '))
n4 = float(input('Digite a quarta nota do aluno:'))

# armazenar as notas em lista
notas = [n1, n2, n3, n4]

# média das notas obtidas
media_notas = sum(notas)/len(notas)

# relatório final
print ('As notas obtidas pelo aluno ao longo do semestre foram {}'.format(notas))
print ('A média obtida pelo aluno foi {}, sendo arredondada para {:.0f}'.format(media_notas, media_notas))

# condições para aprovação
if media_notas < 7:
    print ('O aluno está reprovado')
else:
    print ('O aluno foi aprovado')