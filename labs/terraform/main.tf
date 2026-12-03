terraform {
  required_version = ">= 1.4.0"
}
variable "environment" {
  type = string
  default = "development"
}
resource "terraform_data" "environment" {
  input = { name = var.environment, replicas = 2 }
}
output "environment" {
  value = terraform_data.environment.output
}
