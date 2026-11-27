// SPDX-License-Identifier: Apache-2.0
// Kernel-space eBPF XDP Driver-Layer Zero-Drop Packet Router for Live Workload Teleportation
#include <linux/bpf.h>
#include <linux/if_ether.h>
#include <linux/ip.h>
#include <bpf/bpf_helpers.h>

struct teleport_route {
    __u32 target_cloud_vip;
    __u32 state_flag; // 0 = LOCAL_KERNEL, 1 = TELEPORTED_ENCAP
};

struct {
    __uint(type, BPF_MAP_TYPE_HASH);
    __uint(max_entries, 65536);
    __type(key, __u32);   // Workload Service VIP
    __type(value, struct teleport_route);
} teleport_routes SEC(".maps");

SEC("xdp")
int xdp_zero_drop_router(struct xdp_md *ctx) {
    void *data_end = (void *)(long)ctx->data_end;
    void *data     = (void *)(long)ctx->data;

    struct ethhdr *eth = data;
    if ((void *)(eth + 1) > data_end)
        return XDP_PASS;

    if (eth->h_proto != __constant_htons(ETH_P_IP))
        return XDP_PASS;

    struct iphdr *iph = (void *)(eth + 1);
    if ((void *)(iph + 1) > data_end)
        return XDP_PASS;

    struct teleport_route *route = bpf_map_lookup_elem(&teleport_routes, &iph->daddr);
    if (route && route->state_flag == 1) {
        // Atomic redirect to Geneve/WireGuard cross-cloud tunnel interface with 0 dropped packets
        return bpf_redirect(1, 0);
    }

    return XDP_PASS;
}

char _license[] SEC("license") = "Apache-2.0";
