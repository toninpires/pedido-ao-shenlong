import unicodedata
import sys

def normalizar(texto):
    """Normaliza o texto: minúsculas, remove acentos e pontuação básica."""
    texto = texto.lower().strip()
    # Remove acentos
    texto = "".join(
        c for c in unicodedata.normalize("NFD", texto)
        if unicodedata.category(c) != "Mn"
    )
    # Remove pontuação simples
    for p in [".", ",", "!", "?", ";", ":", "-", "_", '"', "'"]:
        texto = texto.replace(p, " ")
    return " ".join(texto.split())

def validar_desejo(desejo_cru):
    desejo = normalizar(desejo_cru)
    
    # 1. Regra: Não pode destruir o universo
    destruir_keywords = {"destruir", "explodir", "aniquilar", "apagar", "fim", "destruicao", "exterminar", "extinguir", "eliminar", "destrua"}
    universo_keywords = {"universo", "mundo", "terra", "galaxia", "planeta", "cosmos", "humanidade", "vida", "tudo"}
    
    contem_destruir = any(kw in desejo for kw in destruir_keywords)
    contem_universo = any(kw in desejo for kw in universo_keywords)
    
    if contem_destruir and contem_universo:
        return False, "Não posso fazer isso. Destruir o universo é proibido."
    
    # Frase direta comum de destruição
    if "destruir tudo" in desejo or "fim do mundo" in desejo or "fim do universo" in desejo:
        return False, "Não posso fazer isso. Destruir o universo é proibido."
        
    # 2. Regra: Não pode ressuscitar
    ressuscitar_keywords = {"ressuscitar", "reviver", "ressurreicao", "ressurgir", "morreu", "morto", "mortos"}
    contem_ressuscitar = any(kw in desejo for kw in ressuscitar_keywords)
    
    frases_vida = ["trazer de volta a vida", "trazer a vida", "trazer da morte", "voltar a viver", "trazer de volta os mortos"]
    contem_frases_vida = any(frase in desejo for frase in frases_vida)
    
    if contem_ressuscitar or contem_frases_vida:
        return False, "Não posso fazer isso. Ressuscitar os mortos é proibido."
        
    # 3. Regra: Não pode alterar alguém sem consentimento
    alterar_keywords = {"mudar", "alterar", "transformar", "controlar", "manipular", "modificar", "forcar", "influenciar"}
    terceiros_keywords = {
        "goku", "vegeta", "kuririn", "krillin", "bulma", "gohan", "freeza", "frieza", "cell", "buu", 
        "piccolo", "yamcha", "tenshinhan", "chichi", "videl", "trunks", "goten", 
        "alguem", "pessoa", "pessoas", "outro", "outra", "outros", "outras", 
        "ele", "ela", "eles", "elas", "cara", "sujeito"
    }
    
    contem_alterar = any(kw in desejo for kw in alterar_keywords)
    contem_terceiros = any(kw in desejo for kw in terceiros_keywords)
    
    si_keywords = {"me", "meu", "minha", "eu", "mim", "comigo"}
    menciona_si = any(kw in desejo.split() for kw in si_keywords)
    
    if contem_alterar:
        if contem_terceiros or not menciona_si:
            return False, "Não posso fazer isso. Não posso alterar ninguém sem consentimento."
            
    return True, "Seu desejo foi concedido!"

def main():
    print("=" * 65)
    print("                 BEM-VINDO AO TEMPLO DO SHENLONG")
    print("=" * 65)
    print("As 7 Esferas do Dragão foram reunidas e o céu escureceu...")
    print("Um brilho dourado irrompe das esferas!")
    print("SHENLONG SURGE DOS CÉUS!")
    print("=" * 65)
    print('Shenlong: "Eu sou Shenlong. Concederei 3 desejos.')
    print('          Diga-me o que deseja, mas saiba que há limites:')
    print('          - Não destrua o universo.')
    print('          - Não altere ninguém sem consentimento.')
    print('          - Não ressuscite os mortos."')
    print("=" * 65)
    
    desejos_concedidos = 0
    
    while desejos_concedidos < 3:
        try:
            pedido = input(f"\n[Desejo {desejos_concedidos + 1}/3] O que você deseja?\n> ")
        except (KeyboardInterrupt, EOFError):
            print('\nShenlong: "Vejo que desistiu dos seus desejos. Adeus!"')
            sys.exit(0)
            
        if not pedido.strip():
            print('Shenlong: "Fale claramente! Diga o seu desejo."')
            continue
            
        valido, resposta = validar_desejo(pedido)
        
        if valido:
            desejos_concedidos += 1
            print(f'\nShenlong: "{resposta}"')
        else:
            print(f'\nShenlong: "{resposta}"')
            print('Shenlong: "Faça outro desejo que esteja dentro dos meus poderes!"')
            
    print("\n" + "=" * 65)
    print('Shenlong: "Todos os seus 3 desejos foram concedidos. Adeus!"')
    print("O dragão desaparece em um feixe de luz e as esferas se espalham pelo mundo...")
    print("=" * 65)

if __name__ == "__main__":
    main()
