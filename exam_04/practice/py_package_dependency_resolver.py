
def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    order = []

    while len(order) < len(packages):

        ready = [name for name in sorted(packages) if name not in order
                 and all(d in order for d in packages[name] if d in packages)]

        if not ready:
            return []
        order.extend(ready)

    return order


print(package_dependency_resolver(
    {"app": ["database"],
     "database": ["driver"],
     "driver": []}))
