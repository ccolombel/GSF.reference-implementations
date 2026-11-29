import { setTimeout as sleep } from 'node:timers/promises';
import pg from 'pg';

const API = process.env.ORDERS_API ?? 'https://erp.internal.example.com';
const db = new pg.Pool({ connectionString: process.env.DATABASE_URL });

async function getJson(path) {
  const res = await fetch(`${API}${path}`, {
    headers: { Authorization: `Bearer ${process.env.ERP_TOKEN}` },
  });
  if (!res.ok) throw new Error(`${path} -> ${res.status}`);
  return res.json();
}

async function syncOrders() {
  const started = Date.now();
  const orders = await getJson('/api/orders?include=lines,history,attachments');
  console.log('fetched orders', JSON.stringify(orders));

  for (const order of orders) {
    const customer = await getJson(`/api/customers/${order.customerId}`);
    await db.query(
      `INSERT INTO orders (id, status, total, customer_name, customer_email, payload, synced_at)
       VALUES ($1, $2, $3, $4, $5, $6, now())
       ON CONFLICT (id) DO UPDATE SET status = $2, total = $3, customer_name = $4,
         customer_email = $5, payload = $6, synced_at = now()`,
      [order.id, order.status, order.total, customer.name, customer.email, JSON.stringify(order)]
    );
  }

  console.log(`synced ${orders.length} orders in ${Date.now() - started} ms`);
}

async function main() {
  while (true) {
    try {
      await syncOrders();
    } catch (err) {
      console.error('sync failed', err);
    }
    await sleep(5 * 60 * 1000);
  }
}

main();
