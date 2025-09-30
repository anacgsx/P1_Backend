# main.py
from domain.category import Category
from shared.event_dispatcher import dispatcher
import application.event_handlers
import json

categories = []

def show_menu():
    print("\n=== MENU DE CATEGORIAS ===")
    print("1 - Criar categoria")
    print("2 - Listar categorias")
    print("3 - Atualizar categoria")
    print("4 - Ativar/Desativar categoria")
    print("5 - Serializar categoria")
    print("6 - Sair")
    return input("Escolha uma opção: ")

def select_category():
    if not categories:
        print("Nenhuma categoria disponível!")
        return None
    for idx, cat in enumerate(categories):
        print(f"{idx+1}: {cat.name} ({'Ativa' if cat.is_active else 'Inativa'})")
    try:
        sel = int(input("Escolha a categoria: ")) - 1
        if 0 <= sel < len(categories):
            return categories[sel]
    except ValueError:
        pass
    print("Opção inválida!")
    return None

def dispatch_events(cat):
    events = cat.clear_domain_events()
    if events:
        print("Eventos disparados:")
        for event in events:
            print(f" - {event}")
            dispatcher.dispatch(event)
    else:
        print("Nenhum evento disparado.")

# Loop principal
while True:
    choice = show_menu()
    if choice == "1":
        name = input("Nome da categoria: ")
        desc = input("Descrição: ")
        cat = Category(name=name, description=desc)
        categories.append(cat)
        dispatch_events(cat)
    elif choice == "2":
        if not categories:
            print("Nenhuma categoria cadastrada!")
        for cat in categories:
            print(cat)
    elif choice == "3":
        cat = select_category()
        if cat:
            name = input(f"Novo nome ({cat.name}): ") or None
            desc = input(f"Nova descrição ({cat.description}): ") or None
            cat.update(name=name, description=desc)
            dispatch_events(cat)
    elif choice == "4":
        cat = select_category()
        if cat:
            if cat.is_active:
                cat.deactivate()
            else:
                cat.activate()
            dispatch_events(cat)
    elif choice == "5":
        cat = select_category()
        if cat:
            data = cat.to_dict()
            print("Serialização da categoria:")
            print(json.dumps(data, indent=4))
            # Perguntar se quer reconstruir
            rebuild = input("Deseja reconstruir a categoria a partir desse JSON? (s/n): ")
            if rebuild.lower() == "s":
                new_cat = Category.from_dict(data)
                print("Categoria reconstruída:")
                print(new_cat)
    elif choice == "6":
        print("Saindo...")
        break
    else:
        print("Opção inválida!")
