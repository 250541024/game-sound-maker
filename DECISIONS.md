# Sound decisions

**English** | [Türkçe](KARARLAR.md)

Decisions made by ear. A sound with "no decision" does not get into the skill either.
The source, author and link of each sound are in its list file.

## Rule: when a sound is not liked

"I don't fully like it" or "I'm not sure" means there is a problem at the core of the sound. It is not
decorated with effects, it is replaced with another recording. Echo is added only when asked for.

## Rule: door sounds

- Recordings of two different doors are not joined, you can hear that they are not the same door.
- The press and the release of a handle come from the same movement. Even two tries of the same door do not match.
- An opening sound does not start or end with a heavy thud, otherwise it sounds like closing.
- First you hear the handle or the lock, then the hinge. All of it must be recorded in one take.
- Different kinds of doors are different sounds: pull handle (shop, no lock or handle sound, only the push and the bell),
  lever handle (interior door), knob (old house), key (locked door). If the source does not say the kind of handle, we do not make one up.
- Whatever the source says, a sound is named after what it sounds like to the player.

## Sources

- **In use:** Freesound, OpenGameArt, Kenney. Only CC0 recordings.
- When a sound is approved, its license is checked on its page and it is added to [SOURCES.md](SOURCES.md).
- **BigSoundBank:** CC0. It does not want AI tools to download its sounds ([rule](https://bigsoundbank.com/ai.txt)).
  The sounds are chosen on the site and the user downloads their favorites as one zip with a free account.

## Approved sounds

| Kind | Sounds | Winning method |
|---|---|---|
| Button | D1, D2, D4, D5, D7 | Real recording. Making it with code was tried and found "way off" |
| Steel door, closing | X48a | Real recording |
| Wooden door, closing | K5a, K6, K11, K13 | Real recording. If echo is needed, keep it light: 1.5 s, amount 0.35 |
| Opening a closed door | A5 | A real door recorded in one take: handle, lock, opening |
| Lever handle | N5 (handle and opening), N7 (only the handle) | Real recording. The press and the release are from the same movement |
| Turning a knob | T10, T11 | Real recording |
| Turning a key | S4 | Real recording |
| Putting keys down on a table | X38a | Real recording |
| Unlocking | Y1 | Real recording |
| Trying the handle of a locked door | Y3 | Real recording |
| Opening a door left ajar | A2 | Real recording. Not suitable for a closed door |
| Putting a glass on a saucer or table | B1, B2, B7a, B7c | Real recording |
| Dice in backgammon | Z4 | Real recording. The same pack has 29 rolls, variants can come from there |
| Coins | P1, P2, P3 | Real recording |
| Cash register | R1, R2, R3 | Real recording (R3 was made with other objects) |
| Shop door bell | L1, L2a | Real recording |
| Shop door and bell | L11a (pull handle, long creak + L1), L4 (A3 + L1), L9 (A5 + L1) | Two recordings one after another. A3 was not liked alone, but it was liked with the bell |
| Stirring tea | C2, C2a, C2b (small tea glass), C6 (ceramic mug, slow), C9, C10, C11, C13 (fast) | Real recording |

## 4 different variants: the approved method

- If the recording has real repeats, those are used: H1 (D1), H2 (Z4), H3 (P3), H4 (L1).
- If there is only one recording, the speed changes: at most 2% in H5 and H7, at most 6% in H6 and H8. All four were liked.
- Choice: 6% for hits (more variety), 2% for bells and cash registers, which have a clear musical note.

## Part 2, round 1 ([list](listeler/parca2-tur1.json))

| Sound | Decision | Reason |
|---|---|---|
| D1 Light switch | liked | |
| D2 Fuse switch | liked | |
| D3 Menu click made from a piece of wood | disliked | |
| D4 Push switch | liked | The original recording has a little clipping (10 samples), it was still liked by ear |
| D5 Kenney switch 16 | liked | |
| D6 Short click | no decision | Could not tell what sound it is |
| D7 Deep, muffled click | liked | |
| D8 Bright click | no decision | Could not tell what sound it is |
| K1 Old wooden door | disliked | |
| K2 Door that creaks and slams | disliked | The creak is not bad, the slam is bad |
| K3 Door slammed hard | no decision | "It could be changed a bit more". The original recording is clipped, it will not be processed |
| K4 Short, solid door | no decision | Not bad |
| K5 Church door with echo | liked | It could have a bit more echo |
| K6 House door | liked | |
| A1 Old door, long creak | disliked | |
| A2 Dry, ratchety creak | liked | |
| A3 Kenney door opening | liked | |
| A4 House door opening | disliked | |

## Part 2, round 2 ([list](listeler/parca2-tur2.json))

| Sound | Decision | Reason |
|---|---|---|
| S1 Deep button, with code | disliked | Way off. Its length and brightness were close to the target, that was not enough |
| S2 Bright button, with code | disliked | Way off |
| K5 Church door, previous version | no decision | K5a was chosen instead |
| K5a A bit more echo | liked | |
| K5b Much more echo | no decision | K5a was chosen instead |
| K7 Soft closing, no creak | disliked | Not fully liked |
| K8 Soft closing, with creak | liked | |
| K9 Wooden slam 1 | disliked | |
| K10 Wooden slam 2 | disliked | Not fully liked |
| K11 Door closing | disliked | Not fully liked |

## Part 3, round 1 ([list](listeler/parca3-tur1.json))

| Sound | Decision | Reason |
|---|---|---|
| C1 Tea glass and metal spoon | no decision | Not bad, could be improved |
| C2 The spoon is put down at the end | no decision | The spoon at the end is nice, the rest could be improved |
| C3 Glass, slow | no decision | Way off, sounds like a cowbell |
| B1 Cup and saucer | liked | |
| B2 Small cup | liked | |
| B3 Short, high-pitched clink | no decision | Unsure |
| Z1, Z2 Real backgammon | no decision | Sounds more like marbles than dice |
| Z3 Wooden dice | no decision | Needs improvement |
| Z4 Two dice rolling | liked | |
| P1 Putting down coins | liked | "This is very good" |
| P2, P3 Falling coins | liked | |
| R1, R2, R3 Cash register | liked | |
| L1 Short bell | liked | |
| L2 Long bell | no decision | Needs to change |
| L3 Door and bell | no decision | The door opening is weak |

## Part 3, round 2 ([list](listeler/parca3-tur2.json))

| Sound | Decision | Reason |
|---|---|---|
| T1 One die on wood | no decision | Not bad, could be improved |
| T2 Dice on a wooden table | disliked | The fall sounds like a coin |
| T3 Dice on cardboard | disliked | Not fully liked |
| C2, C2a, C2b Tea and spoon | liked | |
| C4 Stir, tap twice | no decision | Could not tell what it is |
| C5 Gentle stirring | liked | |
| B3, B3a Short clink | no decision | The echo was not asked for. The sound itself must change |
| L2a Shortened bell | liked | |
| L4, L5 Door and bell | liked | |

## Part 3, round 3 ([list](listeler/parca3-tur3.json))

| Sound | Decision | Reason |
|---|---|---|
| B4 Cup put on a saucer | disliked | |
| B5 Same cup, another take | no decision | Not bad |
| B6 Saucer put on a table | disliked | Way off |
| B7 Glass put on a table | liked | A small change was asked for, to be compared in round 4 |
| H1-H8 Tries with 4 variants | liked | |

## Part 3, round 4 ([list](listeler/parca3-tur4.json))

| Sound | Decision | Reason |
|---|---|---|
| B7a Glass, higher-pitched | liked | |
| B7c Glass, another take | liked | |
| B7, B7b | no decision | |
| Variants of D2, D4, D5, K5a, B1, B2, C2a, P1, P2 | liked | At most 6% difference |
| Variants of R1, R2, R3, L2a, L4 | liked | At most 2% difference |
| Variants of A2 | liked | Good for a door left ajar. A sound for opening a closed door was also asked for |
| Variants of A3 | disliked | Sounds more like closing |
| Variants of K8 | no decision | The closing should be better |
| Variants of C5 | no decision | The stirring should be clearer |
| Variants of L5 | no decision | Like A2, it does not sound like a closed door opening |

## Part 3, round 5 ([list](listeler/parca3-tur5.json))

| Sound | Decision | Reason |
|---|---|---|
| O1 Metal handle and creak | no decision | The sounds do not seem to come from the same door |
| O2 Door leaves its frame and creak | no decision | Sounds like closing |
| O3 Ordinary door | no decision | Good as closing, bad as opening |
| O4 Heavy wooden door | no decision | Not fully liked |
| L6, L7 Door, creak, bell | no decision | Same problem as O1 and O2 |
| K8, K9 | no decision | Closes with a bang |
| K10 Light creak, hard closing | no decision | The closing is not bad |
| K11 Thin creak, then closing | liked | |
| K12 Short creak, solid closing | no decision | Could not tell what sound it is |
| C5a Gentle stirring | liked | |
| C6 Ceramic mug | liked | Good as slow stirring |
| C7 Fast stirring | no decision | Needs improvement |
| B7x4 Glass variants | liked | |

## Part 3, round 6 ([list](listeler/parca3-tur6.json))

| Sound | Decision | Reason |
|---|---|---|
| A4 Handle and slow opening | no decision | The door opening cannot be heard, the handle sound is not bad |
| A5 Handle, lock, opening | liked | |
| A6 Heavy wooden door | no decision | The last sound seems like closing |
| A7 High-pitched creak | no decision | Not fully clear what it is |
| A8 Long hinge creak | no decision | The start and end are good, the middle is bad |
| L8 Bell and creak | no decision | Not bad for a place with echo, a version without echo was also asked for |
| K11x4 | liked | |
| K13 Interior door | liked | |
| K14 Handle and closing | no decision | The closing is good, the handle sound needs improvement |
| C5ax4 | no decision | Sounds like glass, the source says "cup". It will change |
| C6x4 | liked | |
| C7a The fastest part | no decision | The end is unclear |
| C8 Steady stirring | no decision | Not fast, slow |

## Part 3, round 7 ([list](listeler/parca3-tur7.json))

| Sound | Decision | Reason |
|---|---|---|
| A5x4 | no decision | No note was written |
| A4a, A4b | no decision | A key sound, not a handle. The title of the source says so too. Not bad as a key |
| A8a, A8b Hinge creak | no decision | The creak was not liked, dropped after 3 tries |
| L9 Door and L1 bell | liked | The opening could be improved a little |
| L10 Door and small bell | no decision | Not bad |
| K13x4 | liked | |
| K14a, K14b | no decision | The handle sound makes no sense, cannot tell if it opens or closes. Dropped |
| C9, C10, C11 Fast stirring | liked | |
| C12 Gentle stirring | no decision | Not fully liked, C2 and C6 are enough |

## Part 3, round 8 ([list](listeler/parca3-tur8.json))

| Sound | Decision | Reason |
|---|---|---|
| A5x4, A5x4b | no decision | It was not clear which kind of handle was meant |
| S1x4 Key turns | no decision | Not fully liked, it will be replaced with another recording |
| S2x4 Key and opening | no decision | The key part is not bad, the door opening cannot be heard |
| L9, L9b | no decision | |
| L9a | no decision | The handle is clear, the door opening cannot be heard |
| C9x4 Mug | no decision | Could be improved a bit more |
| C10x4, C11x4 | no decision | The sources say coffee mug and coffee cup, but they sound like a glass |

## Part 3, round 9 ([list](listeler/parca3-tur9.json))

| Sound | Decision | Reason |
|---|---|---|
| M1, M2, M3 Shop door with bell | no decision | The bell was not liked (the L1 bell was liked) |
| M4 Glass door | no decision | Feels like entering a high security place |
| N1 Handle | no decision | Not realistic enough |
| N2 Light interior door | disliked | |
| T4 Metal knob | no decision | Not bad |
| T5, T6 Knob | no decision | Not liked much |
| E1 Old door | no decision | The opening sound was not liked |
| E2 Old door, clearer creak | no decision | |
| S3, S5 Key and door | no decision | Cannot tell that the door opens |
| S4 Key turns once | liked | |
| C9b Mug | no decision | Too deep |
| C13 Coffee cup | liked | |

## Part 3, round 10 ([list](listeler/parca3-tur10.json))

| Sound | Decision | Reason |
|---|---|---|
| L5x4 A2 creak and L1 bell | no decision | No note was written |
| L11, N6 Long creak | no decision | The end of the creak sounds wrong |
| N3 Handle goes down and up | no decision | Not realistic enough |
| N4 Metal handle | no decision | Sounds like a knob being turned |
| N5 Old interior door | no decision | Liked a lot, only the press sound should be more realistic |
| T4x4 Metal knob | no decision | Sounds like a lever handle |
| S6 Key and the A5 door | no decision | A5 sounds like a lever handle, the key should be more realistic |

## Part 3, round 11 ([list](listeler/parca3-tur11.json))

| Sound | Decision | Reason |
|---|---|---|
| N5 | no decision | No note was written |
| N5a, N5b Changed press | no decision | The press and the release do not match |
| N5c Another opening | no decision | Could not tell what sound it is |
| T4x4 Big door with a lever handle | no decision | No note was written |
| N4 Turning a knob | no decision | Should be more realistic |
| L11a Shop door | liked | The start of the creak could be improved a little |
| N6a Interior door left ajar | no decision | The start of the creak needs improvement |
| S7 Key goes in and turns | no decision | Neither of its two sounds was liked |
| S8 Heavy lock | no decision | Better, but needs improvement |

## Part 3, round 12 ([list](listeler/parca3-tur12.json))

| Sound | Decision | Reason |
|---|---|---|
| L11a, L12 Shop door | no decision | No note was written |
| L13, N6c Fuller creak | no decision | This creak is nicer. It is a bit long and should be very slightly deeper |
| N6b Creak with a soft start | no decision | No note was written |
| N7 Press and release, first | no decision | Not bad |
| N8 Press and release, second | no decision | No note was written |
| T7 Knob turns | no decision | Sounds like it is turned in a place with echo |
| T8 Knob, very short | no decision | So short that it is not clear |
| T9 Old knob, with a spring | no decision | Not very bad, should be more realistic |
| S9 Unlocking with a key | no decision | Does not sound like a key at all |
| S10 Deadbolt | no decision | Should be a bit better |

## Part 3, round 13 ([list](listeler/parca3-tur13.json))

| Sound | Decision | Reason |
|---|---|---|
| Y1 Lock opens | liked | |
| Y2 Door opens, short | disliked | Sounds like unlocking |
| Y3 Trying the handle of a locked door | liked | |
| X03 | no decision | Maybe a knob, not clear |
| X26, X42, X47 | no decision | Could not tell what sound it is |
| X28 | no decision | Something with keys, not fully clear what it is |
| X48 | no decision | Sounds like a steel door closing |
| X01 | no decision | The turning is not bad, cannot tell that the key goes in |
| X15 | no decision | No door sound, only keys |
| X38 | no decision | Sounds like keys put down on a table |

## Part 3, round 14 ([list](listeler/parca3-tur14.json))

| Sound | Decision | Reason |
|---|---|---|
| L14 Short creak | no decision | Too short, L15 is better |
| L15 Medium creak | no decision | Not bad |
| N5 Handle, click, light creak | liked | |
| N7 Press and release | liked | |
| T10, T11 Knob | liked | |
| S11 Metal deadbolt | no decision | Does not sound much like a deadbolt. The deadbolt was dropped after 3 tries |
| S12 Light metal deadbolt | no decision | Could not tell what it is |
| Y1x4, Y3x4 | liked | |
| Y4 Door gets locked | no decision | Not liked much, it will be replaced with another recording |
| X15a Keys jingling | no decision | Not bad |
| X38a Putting keys down on a table | liked | |
| X48a Steel door closing | liked | |

## Rejected because of the license

| Recording | Reason |
|---|---|
| [Cash Register Purchase](https://freesound.org/people/Zott820/sounds/209578/) | Marked CC0, but it contains another recording with an Attribution 4.0 license |
| [cash register.wav](https://freesound.org/people/sidequesting/sounds/542568/) | A mix of several recordings, the sources are not given |
| [Key Locking and Unlocking Door](https://freesound.org/people/qubodup/sounds/192057/) | Marked CC0, but its description says "attribution required, CC-BY 3.0" |
