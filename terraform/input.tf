variable "location" {
  description = "Azure region"
  type        = string
}

variable "resource_group_name" {
  description = "Project resource group"
  type        = string
}

variable "key_vault_name" {
  description = "Globally unique Key Vault name"
  type        = string
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "dev"
}

variable "tags" {
  description = "Resource tags"
  type        = map(string)

  default = {
    project     = "azure-keyvault-demo"
    environment = "dev"
    managed_by  = "terraform"
  }
}
