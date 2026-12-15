terraform {
  required_version = ">= 1.15.0"
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

resource "docker_image" "lab4_base" {
  name         = var.instance_type
  keep_locally = true
}

resource "docker_container" "web" {
  name  = "lab4-web"
  image = docker_image.lab4_base.image_id
  command = [
    "sh",
    "-c",
    "echo \"hello from $(hostname)\" | tee /var/log/lab4-boot.log && sleep infinity"
  ]

  labels {
    label = "Name"
    value = "lab4-web"
  }
  labels {
    label = "Env"
    value = "lab4"
  }
}
