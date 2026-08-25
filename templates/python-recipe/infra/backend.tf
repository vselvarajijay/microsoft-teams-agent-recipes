# Configure remote state per recipe. Uncomment the block for your cloud and set a unique key.
#
# AWS (S3 + DynamoDB lock):
# terraform {
#   backend "s3" {
#     bucket         = "your-tf-state-bucket"
#     key            = "recipes/<recipe-name>/terraform.tfstate"
#     region         = "us-east-1"
#     dynamodb_table = "your-tf-lock-table"
#   }
# }
#
# Azure (blob):
# terraform {
#   backend "azurerm" {
#     resource_group_name  = "your-tfstate-rg"
#     storage_account_name = "yourtfstate"
#     container_name       = "tfstate"
#     key                  = "recipes/<recipe-name>.tfstate"
#   }
# }
