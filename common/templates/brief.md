---
type: brief
summary: <one line: what this brief delivers>
phase: <N>
wave: <M>
model: <a builder model, as your task names them>
effort: <low, medium, high, xhigh or max>
depends_on: [<wave-M/slug of each brief this needs merged first>]
files: [<each path this brief may change, the tests below included; fnmatch globs allowed>]
test: "<the command that proves it is done: it runs the tests ## New names lists, with expected values from a source independent of the code under test>"
status: draft
---

# <Title from the plan's table>

## Task

<one short task>

## Context

<each fact the builder needs, by path and line range>

## Tests that pin this behaviour

<each existing test file that pins the behaviour this task changes, one line each on what it pins; or none>

## New names

<each function, class, module, file, config key or flag this task creates, one line each on what it does; or none>
