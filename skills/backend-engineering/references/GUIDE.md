# Backend architecture and stack decisions

Choose existing conventions and the smallest testable boundary. Clean Architecture is a dependency direction, not a mandatory folder tree. Transport translates request/response; application service coordinates policy and domain behavior; infrastructure implements persistence, queue and external adapters. Keep pure business rules independent of network/ORM when beneficial. Prefer single deployable modular service until evidence supports microservices.

| Concern | Node.js | Laravel | Python |
|---|---|---|---|
| Entry boundary | Existing Express middleware/router or Nest controller/guards | Form request, middleware, controller and policy | FastAPI dependency/router or Django view/service |
| Business logic | Inject service/repository through existing module conventions | Application action/service; Eloquent behind appropriate boundary | Plain use case with injected dependencies; framework adapters |
| Concurrency | Bound I/O and CPU work; avoid synchronous long handlers | Short transactions, explicit queue worker limits | Match sync/async libraries, cancellation and resource lifetime |
| Persistence | Parameterized driver/ORM, explicit transaction | DB transaction; check implicit DDL commits | Django atomic or actual ORM session transaction |
| Tests | Existing runner or node:test when supported | Existing PHPUnit/Pest HTTP and database tests | Existing pytest/unittest and matching test client |

Version decisions: S105 release lifecycle, S106 event loop, S107 Express, S108 Nest providers. Verify Node major, module system, middleware/error semantics and package lock; don't assume Express 4/5 async error behavior is identical. S109–S112 Laravel 12.x reference and S117 tests: use actual composer.lock, PHP version, FormRequest validated fields, resource policies, scoped queries, DB transactions and job timing. Laravel 13.x exists; do not upgrade by default. S113 Python 3.13 cancellation, S114 FastAPI dependencies, S115 Django 6.0 atomic/on_commit, S118 tests; check actual Python, ASGI/WSGI, Pydantic/ORM and sync/async support. Do not block the event loop with synchronous I/O or swallow cancellation; cleanup resources in finally. S119 Node tests; retain installed test stack.

Original framework-neutral TypeScript-shaped pseudocode, not target-tested:

~~~ts
async function changeTitle(actor, command, deps) {
  return deps.db.transaction(async (tx) => {
    const task = await tx.tasks.findForUpdate(actor.tenantId, command.id);
    if (!task || !deps.policy.canEdit(actor, task)) {
      throw new DomainError("Not allowed");
    }
    const title = deps.rules.validateTitle(command.title);
    await tx.tasks.updateTitle(task.id, actor.tenantId, title);
    await tx.outbox.add({ type: "TitleChanged", taskId: task.id });
    return { id: task.id, title };
  });
}
~~~

Illustrative interfaces only: confirm actual locking, atomicity, parameter binding, tenant scoping and error mapping; outbox in same transaction where reliable publication is required. Do not infer exactly-once delivery. If external effects occur, isolate them from transaction retries and handle deduplication/reconciliation. Avoid leaking existence of unauthorized records. API Design owns contract semantics, Database Design can advise on schema but no new graph edge, Test Design owns verification. Secure Coding is transitively required through API Design.
