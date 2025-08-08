-- Users
create table if not exists users (
  id serial primary key,
  name text not null,
  email text unique not null,
  password_hash text not null,
  role text not null default 'viewer',
  created_at timestamp with time zone default now()
);

-- Projects
create table if not exists projects (
  id serial primary key,
  name text not null,
  description text,
  created_by_id integer references users(id),
  created_at timestamp with time zone default now()
);

-- Plan files
create table if not exists plan_files (
  id serial primary key,
  project_id integer references projects(id),
  filename text not null,
  stored_path text not null,
  content_type text,
  uploaded_by_id integer references users(id),
  uploaded_at timestamp with time zone default now()
);

-- Takeoff items
create table if not exists takeoff_items (
  id serial primary key,
  project_id integer references projects(id),
  trade text not null,
  item text not null,
  quantity double precision default 0,
  unit text default 'EA',
  waste_factor double precision default 0,
  notes text,
  created_by_id integer references users(id),
  created_at timestamp with time zone default now()
);
