config {
  module "default" {
    enabled = true
  }
}

rule "terraform_unused_declarations" {
  enabled = false
}
