clientes = {"cli_001", "cli_002", "cli_003", "cli_004",
            "cli_005", "cli_006", "cli_007"}
com_grupo = {"cli_001", "cli_002", "cli_003", "cli_004",
             "cli_005", "cli_006"}

print(clientes.issubset(com_grupo))
print(sorted(clientes - com_grupo))
