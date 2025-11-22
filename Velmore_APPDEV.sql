--
-- PostgreSQL database dump
--

-- Dumped from database version 17.4
-- Dumped by pg_dump version 17.4

-- Started on 2025-11-22 18:47:21

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 220 (class 1259 OID 17993)
-- Name: adminstaff; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.adminstaff (
    staffid integer NOT NULL,
    firstname character varying(100),
    lastname character varying(100),
    email character varying(150) NOT NULL,
    phonenumber character varying(50),
    address text,
    accountcreated timestamp without time zone DEFAULT now(),
    passwordhash text,
    role character varying(50),
    lastlogin timestamp without time zone
);


ALTER TABLE public.adminstaff OWNER TO postgres;

--
-- TOC entry 219 (class 1259 OID 17992)
-- Name: adminstaff_staffid_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.adminstaff_staffid_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.adminstaff_staffid_seq OWNER TO postgres;

--
-- TOC entry 4938 (class 0 OID 0)
-- Dependencies: 219
-- Name: adminstaff_staffid_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.adminstaff_staffid_seq OWNED BY public.adminstaff.staffid;


--
-- TOC entry 230 (class 1259 OID 18069)
-- Name: aichatinteraction; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.aichatinteraction (
    interactionid integer NOT NULL,
    message text NOT NULL,
    response text,
    "timestamp" timestamp without time zone DEFAULT now(),
    resolutionstatus character varying(50),
    escalatedtoadmin boolean DEFAULT false,
    customerid integer
);


ALTER TABLE public.aichatinteraction OWNER TO postgres;

--
-- TOC entry 229 (class 1259 OID 18068)
-- Name: aichatinteraction_interactionid_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.aichatinteraction_interactionid_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.aichatinteraction_interactionid_seq OWNER TO postgres;

--
-- TOC entry 4939 (class 0 OID 0)
-- Dependencies: 229
-- Name: aichatinteraction_interactionid_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.aichatinteraction_interactionid_seq OWNED BY public.aichatinteraction.interactionid;


--
-- TOC entry 222 (class 1259 OID 18005)
-- Name: booking; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.booking (
    bookingid integer NOT NULL,
    bookingdate timestamp without time zone DEFAULT now(),
    status character varying(50),
    total_items integer,
    price numeric(10,2),
    customerid integer,
    adminid integer
);


ALTER TABLE public.booking OWNER TO postgres;

--
-- TOC entry 221 (class 1259 OID 18004)
-- Name: booking_bookingid_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.booking_bookingid_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.booking_bookingid_seq OWNER TO postgres;

--
-- TOC entry 4940 (class 0 OID 0)
-- Dependencies: 221
-- Name: booking_bookingid_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.booking_bookingid_seq OWNED BY public.booking.bookingid;


--
-- TOC entry 228 (class 1259 OID 18044)
-- Name: bookingitem; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.bookingitem (
    bookingitemid integer NOT NULL,
    quantity integer NOT NULL,
    notes text,
    bookingid integer NOT NULL,
    productid integer,
    serviceid integer,
    CONSTRAINT bookingitem_check CHECK ((((productid IS NOT NULL) AND (serviceid IS NULL)) OR ((productid IS NULL) AND (serviceid IS NOT NULL))))
);


ALTER TABLE public.bookingitem OWNER TO postgres;

--
-- TOC entry 227 (class 1259 OID 18043)
-- Name: bookingitem_bookingitemid_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.bookingitem_bookingitemid_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.bookingitem_bookingitemid_seq OWNER TO postgres;

--
-- TOC entry 4941 (class 0 OID 0)
-- Dependencies: 227
-- Name: bookingitem_bookingitemid_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.bookingitem_bookingitemid_seq OWNED BY public.bookingitem.bookingitemid;


--
-- TOC entry 218 (class 1259 OID 17983)
-- Name: customer; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.customer (
    customerid integer NOT NULL,
    firstname character varying(100),
    lastname character varying(100),
    email character varying(150),
    phonenumber character varying(50),
    address text,
    accountcreated timestamp without time zone DEFAULT now(),
    passwordhash text
);


ALTER TABLE public.customer OWNER TO postgres;

--
-- TOC entry 217 (class 1259 OID 17982)
-- Name: customer_customerid_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.customer_customerid_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.customer_customerid_seq OWNER TO postgres;

--
-- TOC entry 4942 (class 0 OID 0)
-- Dependencies: 217
-- Name: customer_customerid_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.customer_customerid_seq OWNED BY public.customer.customerid;


--
-- TOC entry 224 (class 1259 OID 18023)
-- Name: product; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.product (
    productid integer NOT NULL,
    prod_name character varying(150),
    prod_description text,
    prod_type character varying(50),
    availability boolean DEFAULT true,
    price numeric(10,2),
    stockquantity integer DEFAULT 0
);


ALTER TABLE public.product OWNER TO postgres;

--
-- TOC entry 223 (class 1259 OID 18022)
-- Name: product_productid_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.product_productid_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.product_productid_seq OWNER TO postgres;

--
-- TOC entry 4943 (class 0 OID 0)
-- Dependencies: 223
-- Name: product_productid_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.product_productid_seq OWNED BY public.product.productid;


--
-- TOC entry 226 (class 1259 OID 18034)
-- Name: service; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.service (
    serviceid integer NOT NULL,
    serv_name character varying(150),
    serv_description text,
    baseprice numeric(10,2),
    estimatedproductiontime integer,
    isactive boolean DEFAULT true
);


ALTER TABLE public.service OWNER TO postgres;

--
-- TOC entry 225 (class 1259 OID 18033)
-- Name: service_serviceid_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.service_serviceid_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.service_serviceid_seq OWNER TO postgres;

--
-- TOC entry 4944 (class 0 OID 0)
-- Dependencies: 225
-- Name: service_serviceid_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.service_serviceid_seq OWNED BY public.service.serviceid;


--
-- TOC entry 232 (class 1259 OID 18085)
-- Name: systemlog; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.systemlog (
    logid integer NOT NULL,
    actiontype character varying(100),
    usertype character varying(50),
    "timestamp" timestamp without time zone DEFAULT now(),
    description text,
    userid integer
);


ALTER TABLE public.systemlog OWNER TO postgres;

--
-- TOC entry 231 (class 1259 OID 18084)
-- Name: systemlog_logid_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.systemlog_logid_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.systemlog_logid_seq OWNER TO postgres;

--
-- TOC entry 4945 (class 0 OID 0)
-- Dependencies: 231
-- Name: systemlog_logid_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.systemlog_logid_seq OWNED BY public.systemlog.logid;


--
-- TOC entry 4732 (class 2604 OID 17996)
-- Name: adminstaff staffid; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.adminstaff ALTER COLUMN staffid SET DEFAULT nextval('public.adminstaff_staffid_seq'::regclass);


--
-- TOC entry 4742 (class 2604 OID 18072)
-- Name: aichatinteraction interactionid; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.aichatinteraction ALTER COLUMN interactionid SET DEFAULT nextval('public.aichatinteraction_interactionid_seq'::regclass);


--
-- TOC entry 4734 (class 2604 OID 18008)
-- Name: booking bookingid; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.booking ALTER COLUMN bookingid SET DEFAULT nextval('public.booking_bookingid_seq'::regclass);


--
-- TOC entry 4741 (class 2604 OID 18047)
-- Name: bookingitem bookingitemid; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.bookingitem ALTER COLUMN bookingitemid SET DEFAULT nextval('public.bookingitem_bookingitemid_seq'::regclass);


--
-- TOC entry 4730 (class 2604 OID 17986)
-- Name: customer customerid; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.customer ALTER COLUMN customerid SET DEFAULT nextval('public.customer_customerid_seq'::regclass);


--
-- TOC entry 4736 (class 2604 OID 18026)
-- Name: product productid; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.product ALTER COLUMN productid SET DEFAULT nextval('public.product_productid_seq'::regclass);


--
-- TOC entry 4739 (class 2604 OID 18037)
-- Name: service serviceid; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.service ALTER COLUMN serviceid SET DEFAULT nextval('public.service_serviceid_seq'::regclass);


--
-- TOC entry 4745 (class 2604 OID 18088)
-- Name: systemlog logid; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.systemlog ALTER COLUMN logid SET DEFAULT nextval('public.systemlog_logid_seq'::regclass);


--
-- TOC entry 4920 (class 0 OID 17993)
-- Dependencies: 220
-- Data for Name: adminstaff; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.adminstaff (staffid, firstname, lastname, email, phonenumber, address, accountcreated, passwordhash, role, lastlogin) FROM stdin;
\.


--
-- TOC entry 4930 (class 0 OID 18069)
-- Dependencies: 230
-- Data for Name: aichatinteraction; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.aichatinteraction (interactionid, message, response, "timestamp", resolutionstatus, escalatedtoadmin, customerid) FROM stdin;
\.


--
-- TOC entry 4922 (class 0 OID 18005)
-- Dependencies: 222
-- Data for Name: booking; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.booking (bookingid, bookingdate, status, total_items, price, customerid, adminid) FROM stdin;
\.


--
-- TOC entry 4928 (class 0 OID 18044)
-- Dependencies: 228
-- Data for Name: bookingitem; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.bookingitem (bookingitemid, quantity, notes, bookingid, productid, serviceid) FROM stdin;
\.


--
-- TOC entry 4918 (class 0 OID 17983)
-- Dependencies: 218
-- Data for Name: customer; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.customer (customerid, firstname, lastname, email, phonenumber, address, accountcreated, passwordhash) FROM stdin;
\.


--
-- TOC entry 4924 (class 0 OID 18023)
-- Dependencies: 224
-- Data for Name: product; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.product (productid, prod_name, prod_description, prod_type, availability, price, stockquantity) FROM stdin;
\.


--
-- TOC entry 4926 (class 0 OID 18034)
-- Dependencies: 226
-- Data for Name: service; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.service (serviceid, serv_name, serv_description, baseprice, estimatedproductiontime, isactive) FROM stdin;
\.


--
-- TOC entry 4932 (class 0 OID 18085)
-- Dependencies: 232
-- Data for Name: systemlog; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.systemlog (logid, actiontype, usertype, "timestamp", description, userid) FROM stdin;
\.


--
-- TOC entry 4946 (class 0 OID 0)
-- Dependencies: 219
-- Name: adminstaff_staffid_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.adminstaff_staffid_seq', 1, false);


--
-- TOC entry 4947 (class 0 OID 0)
-- Dependencies: 229
-- Name: aichatinteraction_interactionid_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.aichatinteraction_interactionid_seq', 1, false);


--
-- TOC entry 4948 (class 0 OID 0)
-- Dependencies: 221
-- Name: booking_bookingid_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.booking_bookingid_seq', 1, false);


--
-- TOC entry 4949 (class 0 OID 0)
-- Dependencies: 227
-- Name: bookingitem_bookingitemid_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.bookingitem_bookingitemid_seq', 1, false);


--
-- TOC entry 4950 (class 0 OID 0)
-- Dependencies: 217
-- Name: customer_customerid_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.customer_customerid_seq', 1, false);


--
-- TOC entry 4951 (class 0 OID 0)
-- Dependencies: 223
-- Name: product_productid_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.product_productid_seq', 1, false);


--
-- TOC entry 4952 (class 0 OID 0)
-- Dependencies: 225
-- Name: service_serviceid_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.service_serviceid_seq', 1, false);


--
-- TOC entry 4953 (class 0 OID 0)
-- Dependencies: 231
-- Name: systemlog_logid_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.systemlog_logid_seq', 1, false);


--
-- TOC entry 4751 (class 2606 OID 18003)
-- Name: adminstaff adminstaff_email_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.adminstaff
    ADD CONSTRAINT adminstaff_email_key UNIQUE (email);


--
-- TOC entry 4753 (class 2606 OID 18001)
-- Name: adminstaff adminstaff_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.adminstaff
    ADD CONSTRAINT adminstaff_pkey PRIMARY KEY (staffid);


--
-- TOC entry 4763 (class 2606 OID 18078)
-- Name: aichatinteraction aichatinteraction_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.aichatinteraction
    ADD CONSTRAINT aichatinteraction_pkey PRIMARY KEY (interactionid);


--
-- TOC entry 4755 (class 2606 OID 18011)
-- Name: booking booking_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.booking
    ADD CONSTRAINT booking_pkey PRIMARY KEY (bookingid);


--
-- TOC entry 4761 (class 2606 OID 18052)
-- Name: bookingitem bookingitem_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.bookingitem
    ADD CONSTRAINT bookingitem_pkey PRIMARY KEY (bookingitemid);


--
-- TOC entry 4749 (class 2606 OID 17991)
-- Name: customer customer_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.customer
    ADD CONSTRAINT customer_pkey PRIMARY KEY (customerid);


--
-- TOC entry 4757 (class 2606 OID 18032)
-- Name: product product_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.product
    ADD CONSTRAINT product_pkey PRIMARY KEY (productid);


--
-- TOC entry 4759 (class 2606 OID 18042)
-- Name: service service_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.service
    ADD CONSTRAINT service_pkey PRIMARY KEY (serviceid);


--
-- TOC entry 4765 (class 2606 OID 18093)
-- Name: systemlog systemlog_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.systemlog
    ADD CONSTRAINT systemlog_pkey PRIMARY KEY (logid);


--
-- TOC entry 4771 (class 2606 OID 18079)
-- Name: aichatinteraction aichatinteraction_customerid_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.aichatinteraction
    ADD CONSTRAINT aichatinteraction_customerid_fkey FOREIGN KEY (customerid) REFERENCES public.customer(customerid) ON DELETE SET NULL;


--
-- TOC entry 4766 (class 2606 OID 18017)
-- Name: booking booking_adminid_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.booking
    ADD CONSTRAINT booking_adminid_fkey FOREIGN KEY (adminid) REFERENCES public.adminstaff(staffid) ON DELETE SET NULL;


--
-- TOC entry 4767 (class 2606 OID 18012)
-- Name: booking booking_customerid_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.booking
    ADD CONSTRAINT booking_customerid_fkey FOREIGN KEY (customerid) REFERENCES public.customer(customerid) ON DELETE SET NULL;


--
-- TOC entry 4768 (class 2606 OID 18053)
-- Name: bookingitem bookingitem_bookingid_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.bookingitem
    ADD CONSTRAINT bookingitem_bookingid_fkey FOREIGN KEY (bookingid) REFERENCES public.booking(bookingid) ON DELETE CASCADE;


--
-- TOC entry 4769 (class 2606 OID 18058)
-- Name: bookingitem bookingitem_productid_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.bookingitem
    ADD CONSTRAINT bookingitem_productid_fkey FOREIGN KEY (productid) REFERENCES public.product(productid);


--
-- TOC entry 4770 (class 2606 OID 18063)
-- Name: bookingitem bookingitem_serviceid_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.bookingitem
    ADD CONSTRAINT bookingitem_serviceid_fkey FOREIGN KEY (serviceid) REFERENCES public.service(serviceid);


-- Completed on 2025-11-22 18:47:22

--
-- PostgreSQL database dump complete
--

INSERT INTO AdminStaff (
    FirstName, LastName, Email, PhoneNumber, Address, PasswordHash, Role
) VALUES (
    'System', 'Administrator', 'admin', '0000000000', 'HQ',
    'pbkdf2_sha256$720000$1zXbBwX3HIZXox09a8ID1F$QmF7E5rUjbDbF8zVQfZG8n4OdjN/kgmL6w1A2oXq2Xw=',
    'Admin'
);


INSERT INTO Customer (
    FirstName, LastName, Email, PhoneNumber, Address, PasswordHash
) VALUES (
    'Test', 'User', 'testuser', '09123456789', 'Unknown Address',
    'pbkdf2_sha256$720000$eEYLk5yqh1QgSMu6FDg5G1$q8C3iLYyOwQfHkdeQRqD3II8GyvwMxkMoXrVViMUDKE='
);