variable "cloud" {
  description = "Target cloud: aws or azure"
  type        = string
}

variable "name" {
  description = "Base name used for provisioned resources"
  type        = string
}

variable "region" {
  description = "Cloud region / location"
  type        = string
}
