# Classe Livro
class Livro:
    def __init__(self, titulo, autor):
        self.__titulo = titulo
        self.__autor = autor

    # Getters
    def get_titulo(self):
        return self.__titulo

    def get_autor(self):
        return self.__autor


# Classe Usuario
class Usuario:
    def __init__(self, nome, matricula):
        self.__nome = nome
        self.__matricula = matricula

    # Getters
    def get_nome(self):
        return self.__nome

    def get_matricula(self):
        return self.__matricula


# Classe Emprestimo
class Emprestimo:
    def __init__(self, usuario, livro):
        self.__usuario = usuario
        self.__livro = livro
        self.__status = "Ativo"

    def exibir_recibo(self):
        print("===== RECIBO DE EMPRÉSTIMO =====")
        print(f"Usuário: {self.__usuario.get_nome()}")
        print(f"Matrícula: {self.__usuario.get_matricula()}")
        print("-------------------------------")
        print(f"Livro: {self.__livro.get_titulo()}")
        print(f"Autor: {self.__livro.get_autor()}")
        print("-------------------------------")
        print(f"Status: {self.__status}")
        print("===============================")


# Instanciação dos objetos
usuario1 = Usuario("Maria Fernanda", "2025001")
livro1 = Livro("Dom Casmurro", "Machado de Assis")

# Criando o empréstimo
emprestimo1 = Emprestimo(usuario1, livro1)

# Exibindo o recibo
emprestimo1.exibir_recibo()