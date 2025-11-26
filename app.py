
import streamlit as st
import json
import os

st.title("Sistema de Pedidos - Delivery & Mesas")

# Load data
if not os.path.exists("data"):
    os.makedirs("data")

produtos_file = "data/produtos.json"
func_file = "data/funcionarios.json"
pedido_file = "data/pedidos.json"

def load_json(path, default):
    if os.path.exists(path):
        with open(path,"r",encoding="utf-8") as f:
            return json.load(f)
    return default

def save_json(path,data):
    with open(path,"w",encoding="utf-8") as f:
        json.dump(data,f,indent=2,ensure_ascii=False)

produtos = load_json(produtos_file, [])
funcs = load_json(func_file, [])
pedidos = load_json(pedido_file, {"contador":1, "lista":[]})

menu = st.sidebar.selectbox("Menu",["Delivery","Mesas","Cadastros"])

if menu=="Cadastros":
    tipo = st.selectbox("Cadastrar:",["Produto","Funcionário"])
    if tipo=="Produto":
        with st.form("prod"):
            codigo = st.number_input("Código", step=1, min_value=1)
            nome = st.text_input("Nome do produto")
            enviado = st.form_submit_button("Salvar")
            if enviado:
                produtos.append({"codigo":codigo,"nome":nome})
                save_json(produtos_file,produtos)
                st.success("Salvo.")
    else:
        with st.form("func"):
            nome = st.text_input("Nome funcionário")
            enviado = st.form_submit_button("Salvar")
            if enviado:
                funcs.append({"nome":nome})
                save_json(func_file,funcs)
                st.success("Salvo.")

if menu=="Delivery":
    st.header("Novo Pedido Delivery")
    next_num = pedidos["contador"]
    st.write(f"**Pedido Nº {next_num}**")

    with st.form("deliv"):
        telefone = st.text_input("Telefone")
        nome = st.text_input("Nome cliente")
        endereco = st.text_input("Endereço")
        numero = st.text_input("Número")

        lista_cod = [p["codigo"] for p in produtos]
        lista_nom = [f'{p["codigo"]} - {p["nome"]}' for p in produtos]
        item = st.selectbox("Pedido (por código)", lista_nom)

        enviado = st.form_submit_button("Finalizar Pedido")

        if enviado:
            linha = {
                "pedido": next_num,
                "telefone": telefone,
                "nome": nome,
                "endereco": endereco,
                "numero": numero,
                "item": item
            }
            pedidos["lista"].append(linha)
            pedidos["contador"] += 1
            save_json(pedido_file,pedidos)
            st.success("Pedido registrado!")

if menu=="Mesas":
    st.header("Mesas")
    with st.form("mesa"):
        mesa = st.number_input("Número da mesa",min_value=1,step=1)
        lista_nom = [f'{p["codigo"]} - {p["nome"]}' for p in produtos]
        item = st.selectbox("Pedido",lista_nom)
        enviar = st.form_submit_button("Salvar")
        if enviar:
            st.success("Pedido da mesa salvo (demonstração).")
