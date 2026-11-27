package enterprise.hypervisor.teleport

default allow_live_teleport = false

allow_live_teleport if {
    input.teleport.total_latency_ms < 500
    input.teleport.dropped_tcp_packets == 0
    input.cryptography.shamir_threshold_k >= 2
    input.cryptography.shamir_total_n >= 3
    input.sovereignty.source_jurisdiction == input.sovereignty.target_jurisdiction
}
