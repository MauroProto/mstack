---
name: vercel-react-native-skills
description: React Native and Expo rules for list performance, native navigation, React Compiler with Reanimated shared values, text rendering, and safe areas in scroll views. Use when building or reviewing a React Native or Expo app.
license: MIT
metadata:
  author: vercel
  version: '1.0.0'
---

# React Native Skills

Thirteen rules for React Native and Expo apps, one file each under `rules/`. Each file says why the rule matters and shows an incorrect and a correct example. Read a rule as `rules/<name>.md`.

## Lists

- `list-performance-virtualize` - Use FlashList for large lists
- `list-performance-item-memo` - Memoize list item components
- `list-performance-callbacks` - Stabilize callback references
- `list-performance-inline-objects` - Avoid inline style objects
- `list-performance-function-references` - Extract functions outside render
- `list-performance-images` - Optimize images in lists
- `list-performance-item-expensive` - Move expensive work outside items
- `list-performance-item-types` - Use item types for heterogeneous lists

## Navigation

- `navigation-native-navigators` - Use native stack and native tabs over JS navigators

## React Compiler

- `react-compiler-reanimated-shared-values` - Handle shared values with compiler

## Rendering

- `rendering-text-in-text-component` - Wrap text in Text components
- `rendering-no-falsy-and` - Avoid falsy && for conditional rendering

## Safe areas

- `ui-safe-area-scroll` - Handle safe areas in ScrollViews
