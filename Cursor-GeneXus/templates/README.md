# GeneXus Object Templates

XML templates for common GeneXus object types. These are starting points for creating objects programmatically via `compose_xpz.py`.

## Usage

1. Copy the template for the desired object type
2. Replace all `{{PLACEHOLDER}}` values with real data
3. Extract GUIDs from an existing XPZ of the target KB:
   ```bash
   python utilities/inspect_xpz.py reference.xpz --json
   ```
4. Use `compose_xpz.py` to package into a valid XPZ:
   ```bash
   python utilities/compose_xpz.py from-objects reference.xpz my_object.xml --out output.xpz
   ```

## Available Templates

| Template | GeneXus Object Type |
|----------|-------------------|
| `procedure-template.xml` | Procedure (with Rules + Source parts) |
| `webpanel-template.xml` | Web Panel (with Events + Layout parts) |
| `masterpage-template.xml` | Web Master Panel / MasterPage |
| `transaction-template.xml` | Transaction (with Structure + Rules + Events) |
| `sdt-template.xml` | Structured Data Type |
| `data-provider-template.xml` | Data Provider (declarative source) |

## Required GUIDs

Every template needs GUIDs that are specific to the target KB. These include:

- **Object type GUID**: identifies the type (Procedure, Transaction, etc.)
- **Part type GUIDs**: identifies each part (Source, Events, Rules, etc.)
- **Object GUID**: unique identifier for the new object

Extract these from the Dependencies and Objects sections of an existing XPZ using `inspect_xpz.py`.
