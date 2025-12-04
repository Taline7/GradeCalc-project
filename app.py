import streamlit as st
import pandas as pd

st.set_page_config(page_title="Controle de Notas", layout="wide")

# MENU LATERAL (PÁGINAS) 
st.sidebar.title("Navegação")
pagina = st.sidebar.radio(
    "Ir para:",
    ["Sobre o app", "Lançar notas", "Relatório final"]
)

# garante estrutura de dados
if "alunos" not in st.session_state:
    st.session_state["alunos"] = []

# PÁGINA 1: SOBRE O APP 
if pagina == "Sobre o app":
    st.title("GradeCalc🧮")

    st.subheader("Objetivo")
    st.write(
        """
        Este aplicativo foi desenvolvido para controlar as notas dos alunos,
        calcular a média (considerando diferentes avaliações) e indicar se
        o aluno está: Aprovado, em recuperação ou reprovado.
        """
    )

    st.subheader("Como funciona?")
    st.markdown(
        """
        - Na página "Lançar notas" você informa o nome do aluno, a quantidade de avaliações,
          as notas e os pesos de cada uma.  
        - Usamos pesos porque, na prática, algumas avaliações (como provas finais) valem
         mais do que outras atividades.
        - O sistema calcula a média ponderada e a situação do aluno automaticamente
          com base nas regras definidas.  
        - Todos os alunos cadastrados vão para a memória do aplicativo e podem ser vistos
          em forma de tabela na página *Relatório final*, junto com estatísticas da turma.
        """
    )

    st.subheader("Regras de cálculo🧠")
    st.markdown(
        """
        - A média é calculada pela fórmula de *média ponderada*:  
          \\( \\text{média} = \\frac{\\sum (nota \\times peso)}{\\sum peso} \\).  
        - Situação do aluno:  
          - Média ≥ 7.0 → *Aprovado*  
          - 5.0 ≤ Média < 7.0 → *Recuperação*  
          - Média < 5.0 → *Reprovado*
        """
    )

# PÁGINA 2: LANÇAR NOTAS 
elif pagina == "Lançar notas":
    st.title("Lançamento de Notas")

    col1, col2 = st.columns(2)

    with col1:
        nome = st.text_input("Nome do aluno:")

        qtd_avaliacoes = st.selectbox(
            "Quantidade de avaliações:",
            [2, 3, 4],
            help="Depende de como a escola organiza as provas/trabalhos."
        )

    st.markdown("---")
    st.subheader("Notas e pesos")

    notas = []
    pesos = []

    for i in range(1, qtd_avaliacoes + 1):
        c1, c2 = st.columns(2)
        with c1:
            nota = st.number_input(
                f"Nota {i}",
                min_value=0.0,
                max_value=10.0,
                step=0.1,
                key=f"nota_{i}"
            )
        with c2:
            peso = st.number_input(
                f"Peso da avaliação {i}",
                min_value=1.0,
                max_value=10.0,
                step=1.0,
                key=f"peso_{i}"
            )
        notas.append(nota)
        pesos.append(peso)

    if st.button("Adicionar aluno"):
        soma_pesos = sum(pesos)
        if soma_pesos == 0:
            st.error("A soma dos pesos não pode ser zero.")
        elif nome.strip() == "":
            st.error("Informe o nome do aluno.")
        else:
            # média ponderada
            soma_ponderada = 0
            for n, p in zip(notas, pesos):
                soma_ponderada += n * p
            media = soma_ponderada / soma_pesos

            if media >= 7:
                situacao = "Aprovado"
            elif media >= 5:
                situacao = "Recuperação"
            else:
                situacao = "Reprovado"

            st.session_state["alunos"].append(
                {
                    "Nome": nome,
                    "Média": round(media, 2),
                    "Situação": situacao
                }
            )

            st.success(f"Aluno {nome} cadastrado com média {media:.2f} ({situacao}).")

# PÁGINA 3: RELATÓRIO FINAL 
elif pagina == "Relatório final":
    st.title("Relatório da Turma")

    if st.session_state["alunos"]:
        df = pd.DataFrame(st.session_state["alunos"])
        st.subheader("Alunos cadastrados")
        st.table(df)

        media_turma = round(df["Média"].mean(), 2)
        aprovados = (df["Situação"] == "Aprovado").sum()
        recuperacao = (df["Situação"] == "Recuperação").sum()
        reprovados = (df["Situação"] == "Reprovado").sum()

        st.markdown("---")
        st.subheader("Estatísticas da turma")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("📐 Média da turma", f"{media_turma:.2f}")
        col2.metric("✅ Aprovados", aprovados)
        col3.metric("✏️ Recuperação", recuperacao)
        col4.metric("❌ Reprovados", reprovados)

    else:
        st.info("Nenhum aluno cadastrado ainda. Use a página *Lançar notas* para iniciar.")