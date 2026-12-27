output "resource_group_name" {
  description = "Created resource group"
  value       = azurerm_resource_group.main.name
}

output "key_vault_name" {
  description = "Created Key Vault"
  value       = azurerm_key_vault.main.name
}

output "key_vault_uri" {
  description = "Key Vault endpoint"
  value       = azurerm_key_vault.main.vault_uri
}

output "key_vault_id" {
  description = "Key Vault resource ID"
  value       = azurerm_key_vault.main.id
}
