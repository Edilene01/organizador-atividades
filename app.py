# -*- coding: utf-8 -*-
"""
Organizador de Atividades Acadêmicas
Projeto desenvolvido na disciplina Lógica de Programação em IA
Curso: Bacharelado em Inteligência Artificial - IFAP
Autora: Edilene Chagas Faria

Aplicação web feita em Python com a biblioteca Streamlit. Ela permite
cadastrar atividades da faculdade, organizar uma agenda por data de entrega,
ligar lembretes e acompanhar um painel com indicadores e gráfico.

Para executar:  streamlit run app.py
"""

import json
import os
from datetime import date, datetime

import pandas as pd
import streamlit as st

# ---------------------------------------------------------------------------
# 1. CONFIGURAÇÕES GERAIS E IDENTIDADE VISUAL
# ---------------------------------------------------------------------------

# Caminho do arquivo onde as atividades ficam salvas (mantém os dados
# mesmo depois de fechar o aplicativo).
PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_DADOS = os.path.join(PASTA_ATUAL, "dados_atividades.json")
ARQUIVO_LOGO = os.path.join(PASTA_ATUAL, "imagens", "logo_ifap.png")

# Paleta de cores da identidade visual do Instituto Federal do Amapá (IFAP).
COR_VERDE = "#2E9B47"        # verde institucional
COR_VERDE_ESCURO = "#1F7D37"  # usado no efeito de passar o mouse
COR_ESCURA = "#281D16"       # texto escuro do logotipo
COR_VERMELHO = "#CD212A"     # vermelho institucional (alertas)

# Listas usadas nos campos de seleção do formulário.
# Disciplinas do período 2026.1.
DISCIPLINAS = [
    "Inovação Tecnológica",
    "Introdução a Inteligência Artificial",
    "Inglês Instrumental",
    "Lógica de Programação em IA",
    "Lógica Matemática",
    "Comunicação Científica e Metodologia",
    "Outra",
]
TIPOS_ATIVIDADE = ["Prova", "Trabalho", "Projeto", "Leitura", "Lista de exercícios", "Seminário"]
PRIORIDADES = ["Alta", "Média", "Baixa"]

# Configuração da página (precisa ser o primeiro comando do Streamlit).
st.set_page_config(
    page_title="Organizador de Atividades Acadêmicas",
    page_icon="📚",
    layout="wide",
)


def aplicar_estilo():
    """Injeta um CSS simples para deixar a interface com as cores da marca."""
    st.markdown(
        f"""
        <style>
            /* Botões principais com a cor verde institucional */
            .stButton > button {{
                background-color: {COR_VERDE};
                color: white;
                border: none;
                border-radius: 8px;
                padding: 0.5rem 1rem;
                font-weight: 600;
            }}
            .stButton > button:hover {{
                background-color: {COR_VERDE_ESCURO};
                color: white;
            }}
            /* Faixa de título no topo */
            .faixa-titulo {{
                background: linear-gradient(90deg, {COR_ESCURA} 0%, {COR_VERDE} 100%);
                padding: 18px 24px;
                border-radius: 12px;
                color: white;
                margin-bottom: 8px;
            }}
            /* Tipografia fluida: cresce no computador e encolhe no celular,
               sempre entre um tamanho mínimo e máximo (clamp). */
            .faixa-titulo h1 {{
                color: white;
                margin: 0;
                font-size: clamp(1.6rem, 1rem + 2.8vw, 2.6rem);
                line-height: 1.15;
            }}
            .faixa-titulo p  {{
                color: #eef6ef;
                margin: 6px 0 0 0;
                font-size: clamp(0.9rem, 0.8rem + 0.6vw, 1.1rem);
            }}
            /* Cartão de cada atividade na agenda */
            .cartao {{
                border: 1px solid #e2e8e3;
                border-left: 6px solid {COR_VERDE};
                border-radius: 10px;
                padding: 14px 18px;
                margin-bottom: 12px;
                background-color: #ffffff;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# 2. FUNÇÕES DE APOIO (carregar, salvar e calcular)
# ---------------------------------------------------------------------------

def carregar_atividades():
    """Lê as atividades salvas no arquivo JSON e devolve uma lista.

    Se o arquivo ainda não existir, devolve uma lista vazia.
    """
    if os.path.exists(ARQUIVO_DADOS):
        try:
            with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
                return json.load(arquivo)
        except (json.JSONDecodeError, OSError):
            # Se o arquivo estiver corrompido, começamos do zero com segurança.
            return []
    return []


def salvar_atividades(lista_atividades):
    """Grava a lista de atividades no arquivo JSON."""
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
        json.dump(lista_atividades, arquivo, ensure_ascii=False, indent=2)


def dias_para_entrega(data_texto):
    """Calcula quantos dias faltam para a data de entrega informada.

    Recebe a data como texto (formato AAAA-MM-DD) e devolve um número inteiro.
    Valor negativo significa que o prazo já passou.
    """
    data_entrega = datetime.strptime(data_texto, "%Y-%m-%d").date()
    return (data_entrega - date.today()).days


def formatar_data(data_texto):
    """Converte a data de AAAA-MM-DD para dd/mm/aaaa (formato brasileiro)."""
    return datetime.strptime(data_texto, "%Y-%m-%d").strftime("%d/%m/%Y")


def classificar_situacao(atividade):
    """Decide a situação de uma atividade usando estrutura condicional (if/else)."""
    if atividade["concluida"]:
        return "Concluída"

    dias = dias_para_entrega(atividade["data_entrega"])
    if dias < 0:
        return "Atrasada"
    elif dias == 0:
        return "Entrega hoje"
    elif dias <= 3:
        return "Próxima"
    else:
        return "Em dia"


# ---------------------------------------------------------------------------
# 3. ESTADO DA APLICAÇÃO
# ---------------------------------------------------------------------------

# st.session_state mantém as informações enquanto o aplicativo está aberto.
if "atividades" not in st.session_state:
    st.session_state.atividades = carregar_atividades()

aplicar_estilo()


# ---------------------------------------------------------------------------
# 4. CABEÇALHO COM LOGOMARCA E TÍTULO
# ---------------------------------------------------------------------------

# A logomarca fica apenas na barra lateral (à esquerda). Aqui exibimos só a
# faixa de título, ocupando toda a largura da página.
st.markdown(
    """
    <div class="faixa-titulo">
        <h1>📚 Organizador de Atividades Acadêmicas</h1>
        <p>Bacharelado em Inteligência Artificial · IFAP &nbsp;|&nbsp;
        Disciplina: Lógica de Programação em IA</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.caption("Aplicação para cadastrar, organizar e acompanhar as entregas da faculdade.")
st.divider()


# ---------------------------------------------------------------------------
# 5. BARRA LATERAL: PERFIL E RESUMO
# ---------------------------------------------------------------------------

with st.sidebar:
    if os.path.exists(ARQUIVO_LOGO):
        st.image(ARQUIVO_LOGO, width=160)

    st.subheader("👩‍🎓 Estudante")
    nome_estudante = st.text_input("Nome", value="Edilene Chagas Faria")
    st.write(f"**Curso:** Bacharelado em IA")
    st.write(f"**Instituição:** IFAP")
    st.divider()

    # Indicadores rápidos calculados a partir das atividades cadastradas.
    total = len(st.session_state.atividades)
    concluidas = sum(1 for a in st.session_state.atividades if a["concluida"])
    pendentes = total - concluidas
    atrasadas = sum(
        1
        for a in st.session_state.atividades
        if not a["concluida"] and dias_para_entrega(a["data_entrega"]) < 0
    )

    st.subheader("📌 Resumo")
    st.metric("Atividades cadastradas", total)
    st.metric("Pendentes", pendentes)
    st.metric("Atrasadas", atrasadas)


# ---------------------------------------------------------------------------
# 6. ABAS PRINCIPAIS
# ---------------------------------------------------------------------------

aba_nova, aba_agenda, aba_painel = st.tabs(
    ["➕ Nova atividade", "📅 Agenda", "📊 Painel"]
)


# ------------------------- ABA 1: NOVA ATIVIDADE ---------------------------
with aba_nova:
    st.subheader("Cadastrar nova atividade")
    st.write("Preencha os campos abaixo para adicionar uma entrega à sua agenda.")

    with st.form("formulario_atividade", clear_on_submit=True):
        col1, col2 = st.columns(2)

        with col1:
            titulo = st.text_input(
                "Título da atividade *",
                placeholder="Ex.: Entregar projeto Streamlit",
            )
            disciplina = st.selectbox("Disciplina *", DISCIPLINAS)
            disciplina_outra = st.text_input(
                "Se escolheu 'Outra', informe o nome da disciplina",
                placeholder="Digite o nome da disciplina",
            )
            tipo = st.radio("Tipo de atividade", TIPOS_ATIVIDADE, horizontal=True)

        with col2:
            data_entrega = st.date_input(
                "Data de entrega *",
                min_value=date.today(),
                format="DD/MM/YYYY",
                help="Escolha a data limite para concluir a atividade.",
            )
            prioridade = st.selectbox("Prioridade", PRIORIDADES, index=1)
            horas_estimadas = st.number_input(
                "Horas estimadas de estudo",
                min_value=0.0,
                max_value=200.0,
                value=2.0,
                step=0.5,
            )

        observacoes = st.text_area(
            "Observações (opcional)",
            placeholder="Anote materiais, links ou detalhes importantes.",
        )

        # Caixa solicitada: ativar lembrete da atividade.
        st.markdown("##### 🔔 Lembrete")
        lembrete_ativo = st.checkbox("Ativar lembrete de atividade")
        antecedencia = st.slider(
            "Avisar com quantos dias de antecedência?",
            min_value=1,
            max_value=30,
            value=3,
            help="Escolha de 1 a 30 dias. Esse valor só é usado quando o "
            "lembrete está ativado.",
        )

        enviado = st.form_submit_button("💾 Salvar atividade")

    # Processamento do formulário com validação de dados.
    if enviado:
        # Define o nome final da disciplina (trata a opção "Outra").
        if disciplina == "Outra":
            nome_disciplina = disciplina_outra.strip()
        else:
            nome_disciplina = disciplina

        # Validação: campos obrigatórios não podem ficar vazios.
        if not titulo.strip():
            st.warning("⚠️ Informe o título da atividade antes de salvar.")
        elif disciplina == "Outra" and not nome_disciplina:
            st.warning("⚠️ Você escolheu 'Outra'. Digite o nome da disciplina.")
        else:
            nova_atividade = {
                "titulo": titulo.strip(),
                "disciplina": nome_disciplina,
                "tipo": tipo,
                "data_entrega": data_entrega.strftime("%Y-%m-%d"),
                "prioridade": prioridade,
                "horas_estimadas": horas_estimadas,
                "observacoes": observacoes.strip(),
                "lembrete_ativo": lembrete_ativo,
                "antecedencia": antecedencia,
                "concluida": False,
            }
            st.session_state.atividades.append(nova_atividade)
            salvar_atividades(st.session_state.atividades)
            st.success(f"✅ Atividade '{titulo}' cadastrada com sucesso!")
            st.balloons()


# ----------------------------- ABA 2: AGENDA -------------------------------
with aba_agenda:
    st.subheader("📅 Agenda de entregas")

    if not st.session_state.atividades:
        st.info(
            "Nenhuma atividade cadastrada ainda. "
            "Use a aba **➕ Nova atividade** para começar."
        )
    else:
        # ---- Lembretes ativos aparecem em destaque no topo ----
        avisos = []
        for atividade in st.session_state.atividades:
            if atividade["concluida"] or not atividade["lembrete_ativo"]:
                continue
            dias = dias_para_entrega(atividade["data_entrega"])
            if dias < 0:
                avisos.append(
                    f"🔴 **{atividade['titulo']}** ({atividade['disciplina']}) "
                    f"está atrasada há {abs(dias)} dia(s)."
                )
            elif dias <= atividade["antecedencia"]:
                avisos.append(
                    f"🔔 **{atividade['titulo']}** ({atividade['disciplina']}) "
                    f"vence em {dias} dia(s)."
                )

        if avisos:
            st.warning("**Lembretes ativos:**\n\n" + "\n\n".join(avisos))

        # ---- Filtros ----
        col_f1, col_f2 = st.columns(2)
        with col_f1:
            filtro_disciplina = st.selectbox(
                "Filtrar por disciplina", ["Todas"] + DISCIPLINAS
            )
        with col_f2:
            filtro_situacao = st.selectbox(
                "Filtrar por situação",
                ["Todas", "Pendentes", "Concluídas", "Atrasadas"],
            )

        # Ordena as atividades pela data de entrega (mais próximas primeiro).
        atividades_ordenadas = sorted(
            enumerate(st.session_state.atividades),
            key=lambda item: item[1]["data_entrega"],
        )

        houve_resultado = False
        for indice, atividade in atividades_ordenadas:
            # Aplica os filtros escolhidos pela usuária.
            if filtro_disciplina != "Todas" and atividade["disciplina"] != filtro_disciplina:
                continue
            situacao = classificar_situacao(atividade)
            if filtro_situacao == "Pendentes" and atividade["concluida"]:
                continue
            if filtro_situacao == "Concluídas" and not atividade["concluida"]:
                continue
            if filtro_situacao == "Atrasadas" and situacao != "Atrasada":
                continue

            houve_resultado = True
            dias = dias_para_entrega(atividade["data_entrega"])

            with st.container():
                st.markdown('<div class="cartao">', unsafe_allow_html=True)
                col_info, col_acao = st.columns([4, 1])

                with col_info:
                    marca = "✅ " if atividade["concluida"] else ""
                    st.markdown(f"**{marca}{atividade['titulo']}**")
                    st.caption(
                        f"{atividade['disciplina']} · {atividade['tipo']} · "
                        f"Prioridade {atividade['prioridade']}"
                    )
                    st.write(
                        f"📆 Entrega: **{formatar_data(atividade['data_entrega'])}**  ·  "
                        f"Situação: **{situacao}**"
                        + (f"  ·  ⏳ {dias} dia(s)" if not atividade["concluida"] else "")
                    )
                    if atividade["observacoes"]:
                        st.caption(f"📝 {atividade['observacoes']}")

                with col_acao:
                    # Botão para concluir ou reabrir a atividade.
                    if not atividade["concluida"]:
                        if st.button("Concluir", key=f"concluir_{indice}"):
                            st.session_state.atividades[indice]["concluida"] = True
                            salvar_atividades(st.session_state.atividades)
                            st.rerun()
                    else:
                        if st.button("Reabrir", key=f"reabrir_{indice}"):
                            st.session_state.atividades[indice]["concluida"] = False
                            salvar_atividades(st.session_state.atividades)
                            st.rerun()

                    # Botão para excluir a atividade.
                    if st.button("Excluir", key=f"excluir_{indice}"):
                        st.session_state.atividades.pop(indice)
                        salvar_atividades(st.session_state.atividades)
                        st.rerun()

                st.markdown("</div>", unsafe_allow_html=True)

        if not houve_resultado:
            st.info("Nenhuma atividade encontrada com os filtros selecionados.")


# ----------------------------- ABA 3: PAINEL -------------------------------
with aba_painel:
    st.subheader("📊 Painel de acompanhamento")

    if not st.session_state.atividades:
        st.info("Cadastre atividades para visualizar os indicadores e o gráfico.")
    else:
        # Monta um DataFrame (tabela) com todas as atividades.
        tabela = pd.DataFrame(st.session_state.atividades)
        tabela["situacao"] = [
            classificar_situacao(a) for a in st.session_state.atividades
        ]
        # Mostra a data de entrega no formato brasileiro (dd/mm/aaaa).
        tabela["data_entrega"] = tabela["data_entrega"].apply(formatar_data)

        # Indicadores em destaque.
        col_a, col_b, col_c, col_d = st.columns(4)
        col_a.metric("Total", len(tabela))
        col_b.metric("Concluídas", int(tabela["concluida"].sum()))
        col_c.metric("Pendentes", int((~tabela["concluida"]).sum()))
        col_d.metric(
            "Horas estimadas", f"{tabela['horas_estimadas'].sum():.1f} h"
        )

        st.divider()

        # Gráfico: quantidade de atividades por disciplina.
        st.markdown("##### Atividades por disciplina")
        contagem = tabela["disciplina"].value_counts()
        st.bar_chart(contagem)

        st.divider()

        # Tabela detalhada com colunas renomeadas para ficar mais clara.
        st.markdown("##### Lista completa de atividades")
        tabela_exibicao = tabela.rename(
            columns={
                "titulo": "Título",
                "disciplina": "Disciplina",
                "tipo": "Tipo",
                "data_entrega": "Entrega",
                "prioridade": "Prioridade",
                "horas_estimadas": "Horas",
                "situacao": "Situação",
            }
        )
        st.dataframe(
            tabela_exibicao[
                ["Título", "Disciplina", "Tipo", "Entrega", "Prioridade", "Horas", "Situação"]
            ],
            use_container_width=True,
            hide_index=True,
        )


# Rodapé com a autoria do projeto.
st.divider()
st.caption("Desenvolvido por Edilene Chagas Faria · Bacharelado em IA · IFAP")
