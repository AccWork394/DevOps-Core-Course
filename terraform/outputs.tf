output "public_ip" {
  value       = docker_container.web.network_data[0].ip_address
  description = "Container IP address"
}

output "ssh_command" {
  value       = "docker exec -it ${docker_container.web.name} sh"
  description = "Shell access command for local container stand-in"
}
