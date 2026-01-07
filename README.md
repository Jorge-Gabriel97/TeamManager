# ⚽ Gerenciador de Times (CLI)

Um sistema simples de gerenciamento de equipes esportivas e jogadores via linha de comando (CLI), desenvolvido em **Python**. Este projeto permite criar times, gerenciar elencos e visualizar a organização das equipes de forma dinâmica.

## 📋 Funcionalidades

O sistema oferece um menu interativo com as seguintes opções:

* **Gerenciar Times:**
  * `1` Adicionar um novo time.
  * `2` Remover um time existente.
  * `3` Listar todos os times cadastrados.
* **Gerenciar Jogadores:**
  * `4` Adicionar um jogador a um time específico.
  * `5` Remover um jogador de um time.
  * `6` Listar todos os jogadores de um time.
* **Controle:**
  * `7` Sair do programa.

## 🛠️ Tecnologias Utilizadas

* **Python 3:** Linguagem principal utilizada para a lógica do sistema.
* **Estruturas de Dados:** Uso de Dicionários (`dict`) e Listas (`list`) para armazenamento em memória volátil.

## 🚀 Como Executar

### Pré-requisitos
Certifique-se de ter o [Python 3.x](https://www.python.org/downloads/) instalado em sua máquina.

### Passo a Passo

1. **Clone o repositório** (ou baixe o arquivo):
   ```bash
   git clone [https://github.com/seu-usuario/gerenciador-de-times.git](https://github.com/seu-usuario/gerenciador-de-times.git)
   ````
## ⚠️ Observações Importantes
Persistência de Dados: Atualmente, os dados são armazenados na memória (RAM). Ao fechar o programa, os times e jogadores cadastrados serão perdidos.

Entrada de Dados: O sistema espera que o usuário digite números inteiros para a seleção de menus e índices.

## 🔜 Melhorias Futuras (Roadmap)
[ ] Implementar persistência de dados (salvar em arquivo .json ou .csv).

[ ] Tratamento de erros (try/except) para evitar falhas caso o usuário digite letras onde se espera números.

[ ] Adicionar verificação para não permitir times com nomes duplicados.

## 🤝 Contribuição
Contribuições são bem-vindas! Sinta-se à vontade para abrir uma issue ou enviar um pull request.
   

   
