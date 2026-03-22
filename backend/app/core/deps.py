def get_current_personal_id() -> int:
    """Dependência que simula um usuário logado (falso single-player).

    No futuro, será substituída por autenticação real (JWT / OAuth2)
    que extrairá o personal_id do token.
    """
    return 1
