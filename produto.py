

from dataclasses import dataclass, asdict


@dataclass
class Produto:
    

    codigo: int
    nome: str
    categoria: str
    preco: float
    quantidade: int

    def __post_init__(self):
        self.validar()

    def validar(self):
        
        if self.codigo <= 0:
            raise ValueError("O codigo deve ser positivo.")
        if not self.nome.strip():
            raise ValueError("O nome nao pode ser vazio.")
        if not self.categoria.strip():
            raise ValueError("A categoria nao pode ser vazia.")
        if self.preco <= 0:
            raise ValueError("O preco deve ser positivo.")
        if self.quantidade < 0:
            raise ValueError("A quantidade nao pode ser negativa.")

    def to_dict(self):
        
        return asdict(self)

    @staticmethod
    def from_dict(dados):
        return Produto(
            codigo=int(dados["codigo"]),
            nome=str(dados["nome"]),
            categoria=str(dados["categoria"]),
            preco=float(dados["preco"]),
            quantidade=int(dados["quantidade"]),
        )
