---- MODULE TeleportSafety ----
EXTENDS Naturals

VARIABLES sourceState, targetState, activeShards, droppedPackets

Init ==
    /\ sourceState = "ACTIVE"
    /\ targetState = "STANDBY"
    /\ activeShards = 3
    /\ droppedPackets = 0

NoDualPrimaryInvariant ==
    ~(sourceState = "ACTIVE" /\ targetState = "ACTIVE")

ZeroPacketLossInvariant ==
    droppedPackets = 0

ShamirQuorumInvariant ==
    activeShards >= 2

Safety ==
    /\ NoDualPrimaryInvariant
    /\ ZeroPacketLossInvariant
    /\ ShamirQuorumInvariant
====
