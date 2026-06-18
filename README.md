# Organizador de Atividades Acadêmicas

**Autora:** Edilene Chagas Faria
**Curso:** Bacharelado em Inteligência Artificial (IFAP)
**Disciplina:** Lógica de Programação em IA

---

## Sobre o projeto

Durante o semestre percebi que controlar prazos de provas, trabalhos e leituras
no papel ou na memória não funcionava bem: sempre escapava alguma entrega. A
partir desse problema do dia a dia, montei este sistema para reunir todas as
atividades da faculdade em um só lugar, organizadas por data, com a opção de
ligar um lembrete para as entregas mais próximas.

O sistema é uma aplicação web feita em Python com a biblioteca Streamlit. Ele
permite cadastrar uma atividade, acompanhar a agenda ordenada pela data de
entrega e visualizar um painel com indicadores e um gráfico por disciplina.

## O que dá para fazer

- **Cadastrar atividades** informando título, disciplina, tipo, data de entrega,
  prioridade, horas estimadas de estudo e observações.
- **Ativar lembrete de atividade** com uma caixa de seleção e escolher com quantos
  dias de antecedência o aviso deve aparecer.
- **Acompanhar a agenda** com as entregas ordenadas da mais próxima para a mais
  distante, ver a situação de cada uma (em dia, próxima, entrega hoje, atrasada
  ou concluída) e filtrar por disciplina ou situação.
- **Marcar como concluída, reabrir ou excluir** uma atividade.
- **Visualizar o painel** com o total de atividades, quantas estão concluídas e
  pendentes, a soma das horas estimadas e um gráfico de barras por disciplina.

Os dados ficam salvos no arquivo `dados_atividades.json`, então as atividades
continuam disponíveis mesmo depois de fechar o programa.

## Como executar

1. Instale as bibliotecas necessárias:

   ```
   pip install -r requirements.txt
   ```

2. Na pasta do projeto, rode o comando:

   ```
   streamlit run app.py
   ```

3. O navegador abre automaticamente no endereço local (normalmente
   `http://localhost:8501`).

## Organização da pasta

```
projeto_streamlit_edilene_chagas_faria/
│
├── app.py                  # código principal da aplicação
├── requirements.txt        # bibliotecas usadas
├── dados_atividades.json   # arquivo onde as atividades são salvas (criado ao usar)
├── README.md               # esta documentação
└── imagens/
    └── logo_ifap.png       # logomarca usada no cabeçalho
```

> As capturas de tela (`tela_inicial.png`, `tela_resultado.png`) são opcionais e
> podem ser adicionadas a esta pasta antes da entrega, caso a professora peça.

## Recursos de programação utilizados

- **Variáveis** com nomes claros em português.
- **Listas e dicionários** para guardar cada atividade e seus dados.
- **Estruturas condicionais (`if`/`elif`/`else`)** para classificar a situação de
  cada atividade e validar o formulário.
- **Laços de repetição (`for`)** para percorrer e exibir as atividades.
- **Funções próprias** para carregar, salvar e calcular informações.
- **Leitura e gravação de arquivo** em formato JSON.

## Componentes do Streamlit usados

Título e descrição, `st.columns`, `st.tabs`, `st.form`, `st.text_input`,
`st.selectbox`, `st.radio`, `st.checkbox`, `st.slider`, `st.date_input`,
`st.number_input`, `st.text_area`, `st.button`, `st.metric`, `st.dataframe`,
`st.bar_chart`, `st.success`, `st.warning`, `st.info` e `st.session_state`.
