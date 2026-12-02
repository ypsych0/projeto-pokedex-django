# POKÉDEX

Sistema em Django para cadastrar treinadores e Pokémon e registrar as capturas de cada treinador. O gerenciamento é feito pelo painel administrativo 



# COMANDOS PARA RODAR O PROJETO

1. ``pip install django ``-> Instala o Django no projeto.
2. ``django-admin startproject nome_do_projeto .`` -> Criando um novo projeto em django.
4. ``python manage.py makemigrations sistema`` -> Cria as migrações dos models do app.
5. ``python manage.py migrate`` -> Aplica as migrações no banco de dados.
6. ``python manage.py createsuperuser`` -> Cria um super usuário para acessar o admin.
7. ``python manage.py runserver`` -> Sobe o servidor 
8. ``python manage.py test`` -> Roda os testes automatizados.



# ESTRUTURA DO PROJETO

1. pokedex -> Configuração do projeto 
2. sistema -> App principal, onde ficam os models, o admin e os testes.
3. sistema/models -> Um arquivo para cada model (treinador, pokemon e captura).



# MODELS

## Treinador
-> Características:
1. nome
2. sobrenome
3. email
4. cidade
5. data da criação
6. mensagem (opcional)
7. ativo = True

## Pokemon
-> Características:
1. nome
2. numero (4 dígitos)
3. tipo
4. data da criação
5. mensagem (opcional)
6. ativo = True

## Captura
-> Características:
1. treinador
2. pokemon
3. data da captura
4. ativa = True
5. observação (opcional)
6. status:
 - T = Tentando (padrão)
 - F = Fugiu
 - C = Capturado
 - S = Solto

-> Um treinador pode ter várias capturas, e um Pokémon pode aparecer em várias capturas.



# PORTAL ADMINISTRATIVO

1. Treinador -> Id, nome, sobrenome, email, cidade, ativo
2. Pokemon -> Id, nome, número, tipo, ativo
3. Captura -> Id, treinador, pokemon, status



# CONFIGURAÇÕES

1. Idioma: pt-br
2. Fuso horário: America/Sao_Paulo




# GRUPO

Lucas, Samuel e Pedro