variable "region" {
  type        = string
  description = "Target region or local environment identifier"
  default     = "local"
}

variable "instance_type" {
  type        = string
  description = "Base container image or cloud instance size"
  default     = "ubuntu:24.04"
}

variable "my_ip" {
  type        = string
  description = "Caller IPv4 address"
  default     = "127.0.0.1"
}

variable "ssh_public_key" {
  type        = string
  description = "SSH public key material"
  sensitive   = true
  default     = ""
}
