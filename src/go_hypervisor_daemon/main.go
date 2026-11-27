package main

import (
	"fmt"
	"time"
)

type CloudQuote struct {
	Provider   string
	Region     string
	SpotUsdHr  float64
	RttMs      float64
}

func main() {
	quotes := []CloudQuote{
		{Provider: "AWS", Region: "us-east-1", SpotUsdHr: 4.85, RttMs: 34.0},
		{Provider: "AZURE", Region: "eastus2", SpotUsdHr: 3.60, RttMs: 21.0},
		{Provider: "GCP", Region: "us-east4", SpotUsdHr: 2.95, RttMs: 14.0},
	}
	best := quotes[0]
	for _, q := range quotes[1:] {
		if q.SpotUsdHr < best.SpotUsdHr {
			best = q
		}
	}
	fmt.Printf("[%s] CAH Go Hypervisor Daemon | Optimal Target: %s (%s) @ $%.2f/hr | RTT: %.1fms | Freeze SLA: 38ms\n",
		time.Now().UTC().Format(time.RFC3339), best.Provider, best.Region, best.SpotUsdHr, best.RttMs)
}
