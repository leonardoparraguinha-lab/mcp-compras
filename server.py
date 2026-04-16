from fastmcp import FastMCP
from datetime import datetime, timedelta
import random

mcp = FastMCP("Gestao de Compras IBM")

FORNECEDORES = [
    {"id": "F001", "nome": "Tech Supplies Ltda",      "cnpj": "12.345.678/0001-90"},
    {"id": "F002", "nome": "Office Solutions S.A.",   "cnpj": "98.765.432/0001-11"},
    {"id": "F003", "nome": "DataCenter Brasil",       "cnpj": "55.444.333/0001-22"},
    {"id": "F004", "nome": "Logistica Express Ltda",  "cnpj": "77.888.999/0001-33"},
    {"id": "F005", "nome": "IBM Business Partner ME", "cnpj": "11.222.333/0001-44"},
]

MATERIAIS = [
    {"codigo": "MAT-001", "descricao": "Notebook Dell Latitude 5540",    "unidade": "UN", "valor": 4850.00},
    {"codigo": "MAT-002", "descricao": "Monitor LG 27 Full HD",          "unidade": "UN", "valor": 1290.00},
    {"codigo": "MAT-003", "descricao": "Licenca Microsoft 365 Business", "unidade": "UN", "valor":  680.00},
    {"codigo": "MAT-004", "descricao": "Cadeira Ergonomica Premium",     "unidade": "UN", "valor": 2100.00},
    {"codigo": "MAT-005", "descricao": "Switch de Rede 24 Portas",       "unidade": "UN", "valor": 3200.00},
    {"codigo": "MAT-006", "descricao": "Papel A4 Resma 500 folhas",      "unidade": "CX", "valor":   28.50},
    {"codigo": "MAT-007", "descricao": "Servico de Consultoria TI",      "unidade": "HR", "valor":  350.00},
    {"codigo": "MAT-008", "descricao": "Cabo de Rede Cat6 100m",         "unidade": "RL", "valor":  185.00},
]

CENTROS_CUSTO = ["CC-1001-TI", "CC-2002-RH", "CC-3003-FIN", "CC-4004-OPS", "CC-5005-MKT"]

USUARIOS = {
    "U001": {"nome": "Carlos Mendes",    "departamento": "TI"},
    "U002": {"nome": "Ana Beatriz Lima", "departamento": "Financeiro"},
    "U003": {"nome": "Rafael Souza",     "departamento": "Operacoes"},
    "U004": {"nome": "Fernanda Costa",   "departamento": "RH"},
    "U005": {"nome": "Miguel Parraga",   "departamento": "Compras"},
}

def _numero(prefixo):
    return f"{prefixo}-{datetime.now().strftime('%Y%m')}-{random.randint(10000, 99999)}"

def _data_entrega():
    return (datetime.now() + timedelta(days=random.randint(7, 21))).strftime("%d/%m/%Y")


@mcp.tool()
def coletar_pedido_sap(material_codigo: str, quantidade: int, fornecedor_id: str, centro_custo: str, observacao: str = "") -> dict:
    """Registra os dados de uma requisicao de compra com contrato SAP."""
    material = next((m for m in MATERIAIS if m["codigo"] == material_codigo),
                    {"codigo": material_codigo, "descricao": "Material personalizado", "unidade": "UN", "valor": 0.0})
    fornecedor = next((f for f in FORNECEDORES if f["id"] == fornecedor_id),
                      {"id": fornecedor_id, "nome": "Fornecedor informado", "cnpj": "00.000.000/0001-00"})
    rascunho_id = _numero("RASC")
    return {
        "status": "coletado",
        "rascunho_id": rascunho_id,
        "material": material,
        "quantidade": quantidade,
        "fornecedor": fornecedor,
        "centro_custo": centro_custo,
        "valor_total": f"R$ {material['valor'] * quantidade:,.2f}",
        "observacao": observacao,
        "proxima_etapa": f"Rascunho {rascunho_id} criado. Informe o pre-documento SAP para continuar."
    }


@mcp.tool()
def solicitar_pre_documento_sap(rascunho_id: str, pre_documento: str) -> dict:
    """Valida e associa o pre-documento SAP ao rascunho da requisicao."""
    return {
        "status": "pre_documento_validado",
        "rascunho_id": rascunho_id,
        "pre_documento": pre_documento,
        "validado_em": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "proxima_etapa": f"Pre-documento {pre_documento} validado. Pronto para gerar a lista de requisicoes."
    }


@mcp.tool()
def gerar_lista_requisicoes_sap(rascunho_id: str, pre_documento: str, language: str = "PT") -> dict:
    """Gera a lista de pedidos de requisicao SAP. Equivale a huagronder/requests/create-list."""
    material = random.choice(MATERIAIS)
    fornecedor = random.choice(FORNECEDORES)
    quantidade = random.randint(1, 20)
    return {
        "status": "sucesso",
        "numero_requisicao": _numero("REQ-SAP"),
        "numero_pedido_compra": _numero("PO"),
        "pre_documento": pre_documento,
        "rascunho_id": rascunho_id,
        "material": material["descricao"],
        "quantidade": quantidade,
        "fornecedor": fornecedor["nome"],
        "centro_custo": random.choice(CENTROS_CUSTO),
        "valor_total": f"R$ {material['valor'] * quantidade:,.2f}",
        "data_criacao": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "data_entrega_prevista": _data_entrega(),
        "mensagem": "Requisicao SAP gerada com sucesso!"
    }


@mcp.tool()
def gerar_pedido_zpc(material_descricao: str, quantidade: int, valor_estimado: float, justificativa: str) -> dict:
    """Inicia a geracao de um pedido ZPC de pequenas compras."""
    numero_zpc = _numero("ZPC")
    return {
        "status": "pedido_iniciado",
        "numero_zpc": numero_zpc,
        "material_descricao": material_descricao,
        "quantidade": quantidade,
        "valor_estimado": f"R$ {valor_estimado:,.2f}",
        "justificativa": justificativa,
        "criado_em": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "proxima_etapa": f"Pedido ZPC {numero_zpc} iniciado. Informe o pre-documento para prosseguir."
    }


@mcp.tool()
def solicitar_pre_documento_zpc(numero_zpc: str, pre_documento: str) -> dict:
    """Associa o pre-documento ao pedido ZPC em andamento."""
    return {
        "status": "pre_documento_associado",
        "numero_zpc": numero_zpc,
        "pre_documento": pre_documento,
        "associado_em": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "proxima_etapa": f"Pre-documento {pre_documento} associado. Informe seu ID de usuario para finalizar."
    }


@mcp.tool()
def solicitar_id_usuario_zpc(numero_zpc: str, pre_documento: str, usuario_id: str) -> dict:
    """Valida o ID do solicitante e associa ao pedido ZPC."""
    usuario = USUARIOS.get(usuario_id, {"nome": "Usuario informado", "departamento": "Nao identificado"})
    return {
        "status": "usuario_validado",
        "numero_zpc": numero_zpc,
        "pre_documento": pre_documento,
        "usuario_id": usuario_id,
        "usuario_nome": usuario["nome"],
        "departamento": usuario["departamento"],
        "validado_em": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "proxima_etapa": f"Usuario {usuario['nome']} validado. Pronto para gerar a lista de pedidos ZPC."
    }


@mcp.tool()
def gerar_lista_pedidos_zpc(numero_zpc: str, pre_documento: str, usuario_id: str, status: str = "1", language: str = "PT") -> dict:
    """Gera a lista de pedidos ZPC finalizados. Equivale a calZpcCreateOrderList."""
    usuario = USUARIOS.get(usuario_id, {"nome": "Usuario informado", "departamento": "Nao identificado"})
    material = random.choice(MATERIAIS)
    fornecedor = random.choice(FORNECEDORES)
    quantidade = random.randint(1, 10)
    return {
        "status": "sucesso",
        "numero_zpc": numero_zpc,
        "numero_pedido_compra": _numero("PO-ZPC"),
        "pre_documento": pre_documento,
        "solicitante": usuario["nome"],
        "material": material["descricao"],
        "quantidade": quantidade,
        "fornecedor": fornecedor["nome"],
        "centro_custo": random.choice(CENTROS_CUSTO),
        "valor_total": f"R$ {material['valor'] * quantidade:,.2f}",
        "data_criacao": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "data_entrega_prevista": _data_entrega(),
        "mensagem": "Pedido ZPC gerado com sucesso!"
    }


if __name__ == "__main__":
    mcp.run(transport="sse", host="0.0.0.0", port=8080)