# 1. Definimos la dependencia compleja (Extraer y validar el Token)
def get_current_user(session: SessionDep, token: TokenDep) -> User:
    # Lógica de desencriptación de JWT y búsqueda del usuario...
    return user

# 2. Creamos un Alias mágico combinando el Tipo (User) y el Metadato (Depends)
CurrentUser = Annotated[User, Depends(get_current_user)]