# Thin Terraform root: compose shared modules from infra/terraform/modules/ for this recipe.
#
# Keep this file small — wire inputs, call modules, expose outputs. Real resource logic
# lives in the reusable modules so the next recipe can reuse it.
#
# Example (AWS):
#
# module "bot_compute" {
#   source      = "../../../../infra/terraform/modules/aws/bot-compute"
#   name        = var.name
#   region      = var.region
#   app_id_ref  = var.microsoft_app_id_secret_arn
# }
#
# Example (Azure):
#
# module "bot_service" {
#   source   = "../../../../infra/terraform/modules/azure/bot-service"
#   name     = var.name
#   location = var.region
# }

terraform {
  required_version = ">= 1.6"
}
